import customtkinter as ctk
from tkinter import messagebox

ctk.set_appearance_mode("system")
ctk.set_default_color_theme("blue")

janela = ctk.CTk()
janela.title("Clínica Vida+")
janela.geometry("600x600")

pacientes = []
agendamentos = []
fila_atendimento = []

def cadastrar_paciente():
    janela_cadastro = ctk.CTkToplevel(janela)
    janela_cadastro.title("Cadastrar Paciente")
    janela_cadastro.geometry("400x350")

    ctk.CTkLabel(janela_cadastro, text="Nome do Paciente:").pack(pady=5)
    nome_entry = ctk.CTkEntry(janela_cadastro, width=300)
    nome_entry.pack(pady=5)

    ctk.CTkLabel(janela_cadastro, text="Idade:").pack(pady=5)
    idade_entry = ctk.CTkEntry(janela_cadastro, width=300)
    idade_entry.pack(pady=5)

    ctk.CTkLabel(janela_cadastro, text="Telefone:").pack(pady=5)
    tel_entry = ctk.CTkEntry(janela_cadastro, width=300)
    tel_entry.pack(pady=5)

    def salvar():
        nome = nome_entry.get()
        idade = idade_entry.get()
        telefone = tel_entry.get()
        if nome and idade.isdigit() and telefone:
            pacientes.append({"nome": nome, "idade": int(idade), "telefone": telefone})
            fila_atendimento.append(nome)
            messagebox.showinfo("Sucesso", f"Paciente {nome} cadastrado!")
            janela_cadastro.destroy()
        else:
            messagebox.showwarning("Aviso", "Preencha todos os campos corretamente.")

    ctk.CTkButton(janela_cadastro, text="Salvar", command=salvar).pack(pady=15)

def marcar_agendamento():
    janela_agendamento = ctk.CTkToplevel(janela)
    janela_agendamento.title("Marcar Agendamento")
    janela_agendamento.geometry("400x350")

    ctk.CTkLabel(janela_agendamento, text="Nome do Paciente:").pack(pady=5)
    nome_entry = ctk.CTkEntry(janela_agendamento, width=300)
    nome_entry.pack(pady=5)

    ctk.CTkLabel(janela_agendamento, text="Data (dd/mm/aaaa):").pack(pady=5)
    data_entry = ctk.CTkEntry(janela_agendamento, width=300)
    data_entry.pack(pady=5)

    ctk.CTkLabel(janela_agendamento, text="Horário:").pack(pady=5)
    hora_entry = ctk.CTkEntry(janela_agendamento, width=300)
    hora_entry.pack(pady=5)

    def salvar_agendamento():
        nome = nome_entry.get()
        data = data_entry.get()
        hora = hora_entry.get()
        if nome and data and hora:
            agendamentos.append({"nome": nome, "data": data, "hora": hora})
            messagebox.showinfo("Sucesso", f"Agendamento para {nome} em {data} às {hora}")
            janela_agendamento.destroy()
        else:
            messagebox.showwarning("Aviso", "Preencha todos os campos corretamente.")

    ctk.CTkButton(janela_agendamento, text="Salvar", command=salvar_agendamento).pack(pady=15)

def ver_lista():
    janela_lista = ctk.CTkToplevel(janela)
    janela_lista.title("Lista de Pacientes")
    janela_lista.geometry("500x400")

    if not pacientes:
        ctk.CTkLabel(janela_lista, text="Nenhum paciente cadastrado.").pack(pady=20)
    else:
        for p in pacientes:
            texto = f"Nome: {p['nome']} | Idade: {p['idade']} | Telefone: {p['telefone']}"
            ctk.CTkLabel(janela_lista, text=texto, anchor="w", justify="left").pack(padx=10, pady=3, fill="x")

def ver_estatisticas():
    janela_est = ctk.CTkToplevel(janela)
    janela_est.title("Estatísticas")
    janela_est.geometry("400x300")

    if not pacientes:
        ctk.CTkLabel(janela_est, text="Nenhum paciente cadastrado.").pack(pady=20)
        return

    total = len(pacientes)
    media = sum(p["idade"] for p in pacientes) / total
    mais_novo = min(pacientes, key=lambda x: x["idade"])
    mais_velho = max(pacientes, key=lambda x: x["idade"])

    ctk.CTkLabel(janela_est, text=f"Total de pacientes: {total}").pack(pady=5)
    ctk.CTkLabel(janela_est, text=f"Idade média: {media:.1f}").pack(pady=5)
    ctk.CTkLabel(janela_est, text=f"Mais novo: {mais_novo['nome']} ({mais_novo['idade']} anos)").pack(pady=5)
    ctk.CTkLabel(janela_est, text=f"Mais velho: {mais_velho['nome']} ({mais_velho['idade']} anos)").pack(pady=5)

def buscar_paciente():
    janela_busca = ctk.CTkToplevel(janela)
    janela_busca.title("Buscar Paciente")
    janela_busca.geometry("400x250")

    ctk.CTkLabel(janela_busca, text="Digite o nome do paciente:").pack(pady=5)
    busca_entry = ctk.CTkEntry(janela_busca, width=300)
    busca_entry.pack(pady=5)

    resultado_label = ctk.CTkLabel(janela_busca, text="")
    resultado_label.pack(pady=10)

    def buscar():
        nome = busca_entry.get().lower()
        encontrados = [p for p in pacientes if nome in p["nome"].lower()]
        if encontrados:
            texto = "\n".join([f"{p['nome']} - {p['idade']} anos - {p['telefone']}" for p in encontrados])
            resultado_label.configure(text=texto)
        else:
            resultado_label.configure(text="Paciente não encontrado.")

    ctk.CTkButton(janela_busca, text="Buscar", command=buscar).pack(pady=10)

def gerenciar_fila():
    janela_fila = ctk.CTkToplevel(janela)
    janela_fila.title("Fila de Atendimento")
    janela_fila.geometry("400x300")

    def atender():
        if fila_atendimento:
            atendido = fila_atendimento.pop(0)
            messagebox.showinfo("Atendimento", f"Paciente {atendido} foi atendido.")
            atualizar_lista()
        else:
            messagebox.showinfo("Fila", "Nenhum paciente na fila.")

    def atualizar_lista():
        for widget in frame_fila.winfo_children():
            widget.destroy()
        if fila_atendimento:
            for nome in fila_atendimento:
                ctk.CTkLabel(frame_fila, text=nome).pack()
        else:
            ctk.CTkLabel(frame_fila, text="Fila vazia.").pack()

    ctk.CTkButton(janela_fila, text="Atender Próximo", command=atender).pack(pady=10)
    frame_fila = ctk.CTkFrame(janela_fila)
    frame_fila.pack(fill="both", expand=True, padx=10, pady=10)
    atualizar_lista()

ctk.CTkLabel(janela, text="Qual função?", font=("Arial", 22, "bold")).pack(pady=20)

ctk.CTkButton(janela, text="Cadastrar Paciente", width=250, command=cadastrar_paciente).pack(pady=10)
ctk.CTkButton(janela, text="Marcar Agendamento", width=250, command=marcar_agendamento).pack(pady=10)
ctk.CTkButton(janela, text="Ver Lista de Pacientes", width=250, command=ver_lista).pack(pady=10)
ctk.CTkButton(janela, text="Ver Estatísticas", width=250, command=ver_estatisticas).pack(pady=10)
ctk.CTkButton(janela, text="Buscar Paciente", width=250, command=buscar_paciente).pack(pady=10)
ctk.CTkButton(janela, text="Fila de Atendimento", width=250, command=gerenciar_fila).pack(pady=10)

janela.mainloop()
s