from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
import time
Usuario = "Seu ra"
User = Seu digito se for letra entre "" e numero e so 9 exemplo
Senha = "Sua senha"

# Cria as opções do navegador (opcional)
options = Options()
options.add_argument("--start-maximized")  # abre em tela cheia

# Cria o serviço do driver (novo jeito)
service = Service()

# Inicia o navegador Chrome
driver = webdriver.Chrome(service=service, options=options)

# Abre o Google
driver.get("https://saladofuturo.educacao.sp.gov.br/login-alunos")

# Clica no botão
def Enter():
    time.sleep(5)
    Campo = driver.find_element(By.ID, "input-usuario-sed")
    Campo.send_keys(Usuario)
    Ra = driver.find_element(By.NAME, "digito-ra")
    Ra.send_keys(User)
    Key = driver.find_element(By.ID, "input-senha")
    Key.send_keys(Senha)
    Boto = driver.find_element(By.ID, "botao-login")
    Boto.click()
    time.sleep(3.1)

def Tarefas():
    TarefasCheck = driver.find_element(By.XPATH, "//p[contains(text(), 'Tarefa SP')]/parent::div")
    TarefasCheck.click()
    time.sleep(2)
    ReaisTarefas = driver.find_element(By.CSS_SELECTOR, '[data-testid="status-cartao-tarefa"]')
    ReaisTarefas.click()
    time.sleep(4)
    TarefaMaker = driver.find_element(By.XPATH, "//button[p[contains(text(), 'Prosseguir para a tarefa')]]")
    TarefaMaker.click()
    # Entra na sala e nas tarefas

def CheckTarefas():
    tableSwitch = driver.find_elements(By.CSS_SELECTOR, "input.PrivateSwitchBase-input.css-1m9pwf3")
    print("Tarefas debuging: ", (tableSwitch))

def AnserCheck():
    Enter()
    Tarefas()
    CheckTarefas()

while True:
    print("Tarefa maker 0.2")
    time.sleep(0.5)
    print("By dexcer")
    time.sleep(0.5)
    print("Sintaxes: ?começar ?parar ?tempo <Tempo em numeros> (recomendado: 10 ~~ 25 segundos)")
    time.sleep(0.5)
    Resposta = input("Digite para começar")
    if Resposta == "?começar":
        AnserCheck()
    print("Checado,digite outro comando")
# "Prosseguir para a tarefa"
