import machine
import dht
import utime
from machine import I2C, Pin
from pico_i2c_lcd import I2cLcd

# --- Configuração do I2C e LCD ---
# Endereço I2C padrão para a maioria dos módulos (pode ser 0x27 ou 0x3F)
I2C_ADDR = 0x27
# Número de linhas e colunas do LCD
I2C_NUM_ROWS = 2
I2C_NUM_COLS = 16

# Inicializa o I2C (I2C0 nos pinos GP4 e GP5)
i2c = I2C(0, sda=Pin(4), scl=Pin(5), freq=400000)

# Inicializa o objeto LCD
# Se houver erro de conexão, verifique o endereço I2C_ADDR
try:
    lcd = I2cLcd(i2c, I2C_ADDR, I2C_NUM_ROWS, I2C_NUM_COLS)
except OSError:
    print(f"Erro: LCD não encontrado no endereço I2C {hex(I2C_ADDR)}")
    machine.reset() # Reinicia se não achar o LCD

# --- Configuração do DHT11 ---
# Sensor DHT11 conectado ao pino GP28
sensor_dht = dht.DHT11(Pin(28))

# Função para ler o sensor e atualizar o display
def ler_e_mostrar():
    try:
        # Tenta fazer a leitura do DHT11 (aguarda 2 segundos entre leituras)
        sensor_dht.measure()
        temperatura = sensor_dht.temperature()
        umidade = sensor_dht.humidity()

        # Limpa o LCD antes de escrever
        lcd.clear()

        # Escreve na primeira linha (linha 0, coluna 0)
        lcd.move_to(0, 0)
        # O caractere '\xdf' é o símbolo de grau (°) na tabela de fontes do LCD
        lcd.putstr(f"Temp: {temperatura:.1f}\xdfC")

        # Escreve na segunda linha (linha 1, coluna 0)
        lcd.move_to(0, 1)
        lcd.putstr(f"Umid: {umidade:.1f}%")

        print(f"Lido: T={temperatura}°C, U={umidade}%")

    except OSError as e:
        # DHT11 é sensível a falhas de leitura
        lcd.clear()
        lcd.move_to(0, 0)
        lcd.putstr("Erro na Leitura")
        print("Erro ao ler o sensor DHT11:", e)

# Mensagem inicial
lcd.putstr("Iniciando...")
utime.sleep(2)

# Loop principal
while True:
    ler_e_mostrar()
    # Espera 3 segundos antes da próxima leitura (DHT11 precisa de tempo)
    utime.sleep(3)