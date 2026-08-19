# Manual de Calouros - CORO

Este repositório foi criado para ajudar os novos integrantes a se ambientarem com o laboratório nesta etapa inicial. 

O objetivo final é criar e salvar o mapa do Laboratório pelo programa RViz e fazer o robô se locomover de forma autônoma a partir de um ponto selecionado no mapa.


---
## Bateria

Antes de ligar o robô, sempre verifique a tensão da bateria. Essa etapa é essencial para evitar danos à bateria e garantir sua maior vida útil.

O robô utiliza uma bateria LiPo (Lítio-Polímero) do tipo 3S, composta por 3 células ligadas em série. Cada célula possui tensão nominal de 3,7 V, resultando em uma tensão nominal total de 11,1 V. Quando totalmente carregada, a bateria atinge 12,6 V (4,2 V por célula).

Para preservar a vida útil da bateria, recomenda-se não utilizá-la abaixo de aproximadamente 20% de carga. Em uma bateria 3S, isso corresponde a cerca de 11,2 V em repouso. Tensões iguais ou inferiores a 9,9 V (3,3 V por célula) indicam um estado crítico e a bateria deve ser recarregada imediatamente. Evite continuar utilizando a bateria nessa condição.

|     Carga aproximada | Tensão por célula |   Tensão total (3S) |
| -------------------: | ----------------: | ------------------: |
|                 100% |            4,20 V |             12,60 V |
|                  80% |          ≈ 4,05 V |           ≈ 12,15 V |
|                  50% |          ≈ 3,85 V |           ≈ 11,55 V |
|                  20% |          ≈ 3,74 V |           ≈ 11,22 V |
| 0% (não recomendado) |          ≈ 3,30 V |            ≈ 9,90 V |





---

## Conexão via SSH

Nas primeiras aplicações, é comum que o robô possua um módulo embarcado com algum computador acoplado. Para acessar esse computador sem a necessidade de conexão por cabo, utilizamos o **SSH (Secure Shell)**. O seu computador deve estar conectado na mesma rede Wi-Fi do computador embarcado para funcionar.

Para se conectar remotamente a partir de outro computador:
```bash
ssh usuario@ip_do_servidor
```
Caso seja necessário abrir janelas de programas do computador remoto:
```bash
ssh usuario@ip_do_servidor -XY
```
Depois de já estar conectado à rede, também é possível acessar pelo nome de rede local do dispositivo:
```bash
ssh usuario@nome.local -XY
```
---

## Comunicacao via rede

Para que o seu computador receba os dados do robô, é necessário configurar os parâmetros do ROS para se conectar ao mesmo Master que o robô. Para fazer isso acesse o terminal do seu computador e use:
```bash
 nano ~/.bashrc
```
Dentro do arquivo .bashrc adicione 2 linhas de codigo usando o IP do Master (nesse caso o do computador acoplado):
```bash
export ROS_MASTER_URI=http://ip_do_computador_acoplado:11311
export ROS_HOSTNAME=ip_do_computador_acoplado
```
Caso não seja mais necessário usar esse IP específico (por exemplo, ao fazer uma simulação), basta comentar essas duas linhas de código utilizando "#".

---

## SLAM

**SLAM (Simultaneous Localization and Mapping)** é a técnica usada para que um robô consiga **mapear o ambiente** enquanto, ao mesmo tempo, **descobre sua própria posição dentro dele**.  

- **Mapping (Mapeamento):** o robô cria um mapa do ambiente usando sensores como laser, câmeras ou sonar.  
- **Localization (Localização):** o robô calcula onde ele está nesse mapa em tempo real.  
- **Simultaneous (Simultâneo):** esses dois processos acontecem ao mesmo tempo, o que torna o problema desafiador.  

Na prática, o SLAM é fundamental para que robôs móveis possam navegar em ambientes desconhecidos sem depender de mapas pré-existentes.  

No ROS, um dos pacotes mais usados para isso é o **Gmapping**, que utiliza dados do laser e da odometria do robô (ou de uma câmera, por exemplo) para construir o mapa e estimar a posição ao mesmo tempo.

---

## iRobot Create

O robô mais simples para começar a aprender no laboratório é o iRobot Create. Já existe um repositório no GitHub contendo todos os seus drivers para diversas versões do ROS.
```bash
https://github.com/AutonomyLab/create_robot
```

---

## Transformadas

Para que o robô saiba sua posição no espaço, ele precisa de transformadas que conectem todos os seus elementos acoplados. No caso do iRobot Create, ele possui um módulo com um laser e uma câmera. Cada um desses elementos possui transformadas com valores baseados em medições de distância realizadas no laboratório, correspondentes do centro do robô até o elemento acoplado, além de outros parâmetros, como especificado nos comandos. É recomendável realizar suas próprias medições para maior precisão.

Foram usadas: 
- 1  transformada estática para o robô localizar o laser (Hokuyo);
- 2 para localizar a câmera;
- 1 transformada dinâmica (pacote odom_tf_publisher_cpp).
  
  Cada parâmetro corresponde a uma distância ou rotação em relação a cada eixo do espaço.

Transformada dinâmica:
```bash
rosrun odom_tf_publisher_cpp odom_to_tf
```
Transformada do laser:
```bash
rosrun tf static_transform_publisher 0.065 0.0 0.2 0 0 3.1416 base_link laser0_frame 100
```
Transformadas da câmera:
```bash
rosrun tf static_transform_publisher 0.14 0.0 0.16 0 0 0 base_link camera_odom_frame 100
```
e
```bash
rosrun tf static_transform_publisher 0.14 0.0 0.16 0 0 0 base_link camera_accel_optical_frame 100
```

---

## Laser Hokuyo

O laser é a ferramenta para o escaneamento do ambiente, e aprender a usá-lo é essencial. 

Primeiro passo é conferir se a porta ethernet possui um endereço IP 

```bash
ifconfig
```
O endereço IP é importante para a comunicação entre computador e laser.

Caso a entrada não possua o endereço é necessario que seja feito uma atribuição manualmente.

Para ativar o laser use o comando:
```bash
roslaunch hokuyo_3dscan Hokuyo3D.launch
```
Para visualizar o funcionamento do laser pelo RVIZ:
1. Abra o RVIZ
2. No canto inferior esquerdo clique em Add --> By topic --> LaserScan
3. Em fixed Frame digite/escolha "laser0_frame" 

---

## Câmera T265

A câmera usada no modulo acoplado tem como principal funcao fornecer a sua odometria. Isso pode ajudar em varias casos, como por exemplo o SLAM (Simultaneous Localization and Mapping) 
Para ativar o laser use o comando:
```bash
roslaunch realsense2_camera rs_t265.launch
```
A câmera possui diversos tópicos publicados, como odometria, imagem, entre outros. No momento inicial, o mais importante é o tópico de odometria.

---

## Mapeamento usando SLAM

Depois de ativar o laser, a câmera e as transformadas, já é possível começar a usar o SLAM com o Gmapping. Para executá-lo, utilize o comando:
```bash
rosrun gmapping slam_gmapping scan:=/scan _base_frame:=base_link _odom_frame:=odom _linearUpdate:=0.05 _angularUpdate:=0.05 _map_update_interval:=0.5 odom:=/camera/odom/sample
```
Para visualizar o mapa pelo RVIZ:
1. No canto inferior esquerdo clique em Add --> By topic --> Map
2. Em fixed Frame digite/escolha "map"

---

## Comando ponto a ponto

O comando abaixo utiliza um pacote (já existente neste repositório) que permite selecionar um ponto no RViz e publica uma velocidade (cmd_vel) para que o robô se desloque até o ponto escolhido.
```bash
rosrun simple_nav simple_nav_node
```
Para escolher um ponto pelo RVIZ:
1. Na barra superior escolha 2D Nav Goal (seta roxa)
2. Aperte no lugar escolhido para o robô ir


