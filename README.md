# Manual de Calouros - CORO

Este repositório foi criado para ajudar os novos integrantes a se ambientarem com o laboratório nesta etapa inicial.  

---

## Primeiros passos
A melhor maneira de comecar a entender os conceitos de robotica usados no laboratorio eh comecar pelo robo mais simples do lab que eh o iRobot Create. Nas aplicacoes usadas no inicio eh comum o robo ter um modulo embarcado com algum cumputador. Para poder usar o computador sem estar conectado por fio nele de fato eh interessante o uso do SSH. Os comandos basicos para usar o SSH remotamente por outro computador sao "ssh usuario@ip_do_servidor". Para poder usar os recursos graficos do computador use "ssh usuario@ip_do_servidor -XY". E depois que ja tiver entrado pode usar tambem o seguinte comando "ssh usuario@nome.local -XY".

## Conexão via SSH

A melhor maneira de começar a entender os conceitos de robótica aplicados no laboratório é utilizando o robô mais simples disponível: o **iRobot Create**.  

Nas primeiras aplicações, é comum que o robô possua um módulo embarcado com algum computador acoplado. Para acessar esse computador sem a necessidade de conexão por cabo, utilizamos o **SSH (Secure Shell)**.  

### Comando básico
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

