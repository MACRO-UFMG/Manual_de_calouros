# Manual de Calouros - CORO

Este repositório foi criado para ajudar os novos integrantes a se ambientarem com o laboratório nesta etapa inicial.  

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

Para o seu computador receber os dados do robo voce precisa configurar os seus parametros do ROS para se conectar no mesmo Master que o robo. 

Para fazer isso acesse o terminal do seu computador e use:
```bash
 nano ~/.bashrc
```
Dentro do arquivo .bashrc adicione 2 linhas de codigo usando o IP do Master (nesse caso o do computador acoplado):
```bash
export ROS_MASTER_URI=http://ip_do_computador_acoplado:11311
export ROS_HOSTNAME=ip_do_computador_acoplado
```
Caso nao precise mais usar este IP especifico (como por exemplo fazer uma simulacao) apenas comente estas 2 linhas de codigo usando "#"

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

O robô mais simples para comecar a usar para aprender no laboratorio eh o iRobot Create. Serao usados repositorios ja existentes

---

## Transformadas

Para o robo saber onde ele esta no espaco ele precisa de transformadas conectando todos seus elementos. Foram usadas: 
- 1  transformada estatica para o robo localizar o laser (Hokuyo) 
- 2 para localizar a camera 
- 1 transformada dinamica (pacote odom_tf_publisher_cpp).
  
  Cada parâmetro corresponde a uma distância ou rotação em relação a cada eixo do espaço

Transformada dinâmica:
```bash
rosrun odom_tf_publisher_cpp odom_to_tf
```
Transformada do laser:
```bash
rosrun tf static_transform_publisher 0.065 0.0 0.2 0 0 3.1416 base_link laser0_frame 100
```
Transformadas da câmera
```bash
rorun tf static_transform_publisher 0.14 0.0 0.16 0 0 0 base_link camera_odom_frame 100
```
e
```bash
rorun tf static_transform_publisher 0.14 0.0 0.16 0 0 0 base_link camera_accel_optical_frame 100
```
---

## Laser Hokuyo

O laser eh a ferramenta para escaneamento do ambiente e aprender a usa-lo eh essencial. 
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
Para visualizar o funcionamento da câmera pelo RVIZ:
1. Abra o RVIZ
2. No canto inferior esquerdo clique em Add --> By topic --> (
3. Em fixed Frame digite/escolha "laser0_frame"

---

## Transformadas

Para o robo saber onde ele esta no espaco ele precisa de transformadas conectando todos seus elementos. Foram usadas: 
- 1  transformada estatica para o robo localizar o laser (Hokuyo) 
- 2 para localizar a camera 
- 1 transformada dinamica (pacote odom_tf_publisher_cpp).
  
  Cada parâmetro corresponde a uma distância ou rotação em relação a cada eixo do espaço

Transformada dinâmica:
```bash
rosrun odom_tf_publisher_cpp odom_to_tf
```
Transformada do laser:
```bash
rosrun tf static_transform_publisher 0.065 0.0 0.2 0 0 3.1416 base_link laser0_frame 100
```
Transformadas da câmera
```bash
rorun tf static_transform_publisher 0.14 0.0 0.16 0 0 0 base_link camera_odom_frame 100
```
e
```bash
rorun tf static_transform_publisher 0.14 0.0 0.16 0 0 0 base_link camera_accel_optical_frame 100
```


rosrun gmapping slam_gmapping scan:=/scan _base_frame:=base_link _odom_frame:=odom _linearUpdate:=0.05 _angularUpdate:=0.05 _map_update_interval:=0.5 odom:=/camera/odom/sample
rosrun simple_nav simple_nav_node
