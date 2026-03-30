# Uso do MicroPython no Raspberry Pi Pico (2020)

1. Preparação do VS Code
Abra o VS Code.

Vá ao ícone de Extensions (ou aperte Ctrl+Shift+X).

Procure por "MicroPico" (antiga Pico-W-Go) e clique em Install.

Certifique-se de que você tem o Python instalado no seu Windows (baixe na Microsoft Store ou em python.org).

2. Configurando o Raspberry Pi Pico
Para o VS Code "conversar" com a placa, ela precisa estar rodando o firmware do MicroPython:

Segure o botão BOOTSEL do Pico e conecte-o ao USB.

Ele aparecerá como um pendrive chamado RPI-RP2.

Arraste o arquivo .uf2 do MicroPython para dentro dele (baixe o mais recente no site oficial do Raspberry Pi).

A placa vai reiniciar e o "pendrive" vai sumir.

3. Conectando e Programando
Com o MicroPico instalado, você verá uma barra azul na parte inferior do VS Code.

Clique em "Pico Disconnected" (ou use o Command Palette Ctrl+Shift+P e digite MicroPico: Connect).

Assim que aparecer "Pico Connected", o terminal do VS Code se tornará o REPL do MicroPython (onde você pode digitar comandos diretamente na placa).

4. Rodando seu Código de "Ponte de Internet"
Para usar aquele código que te passei anteriormente no VS Code:

Crie um arquivo chamado main.py.

Cole o código do Pico nele.

Clique com o botão direito no arquivo e selecione "MicroPico: Run current file on Pico".

Dica de Ouro: No Windows, o VS Code e o script Python do PC (o "garçom") não podem usar a mesma porta COM ao mesmo tempo.

Para rodar o script do PC que busca a internet, você deve primeiro clicar em "Disconnect" no MicroPico do VS Code.
