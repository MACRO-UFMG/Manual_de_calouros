# Manual de Calouros - CORO

Este repositório foi criado para ajudar os novos integrantes a se ambientarem com o laboratório nesta etapa inicial.  


## Conexão via SSH

A melhor maneira de começar a entender os conceitos de robótica aplicados no laboratório é utilizando o robô mais simples disponível: o **iRobot Create**.  

Nas primeiras aplicações, é comum que o robô possua um módulo embarcado com algum computador acoplado. Para acessar esse computador sem a necessidade de conexão por cabo, utilizamos o **SSH (Secure Shell)**.  

### Comandos básicos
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

