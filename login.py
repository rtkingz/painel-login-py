from PySimpleGUI import PySimpleGUI as sg

# Layout
sg.theme('DarkBlue3')
layout = [
    [sg.Text('Login'), sg.Input(key='Login')],
    [sg.Text('Senha'), sg.Input(key='Senha',password_char='*')],
    [sg.Checkbox('Salvar o Login?')],
    [sg.Button('Entrar')]
]
# Janela (Box)
janela = sg.Window('Tela de Login', layout)
#Ler os eventos
while True:         
    eventos, valores = janela.read()
    if eventos == sg.WIN_CLOSED:
        break
    if eventos == 'Entrar':
        if valores['Login'] == 'admin' and valores['Senha'] == 'admin123':
            sg.popup('Login realizado com sucesso!')