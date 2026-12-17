
import random

with open("perguntas.txt", "r") as perguntas:
	conteudo = perguntas.read()
	perg = conteudo.strip().split("\n\n")

def prox_pergunta():
	proxima = random.choice(perg)
	return proxima

while True:
	proxima = prox_pergunta()
	print(proxima)
	print("Digite sair se quiser sair ")
	resposta = input("Escolha a sua resposta: ")
	if resposta == "sair":
		break
	else:
		if	proxima == perg[0]:
			if resposta == "b":
				print("Resposta certa")
			else:
				print("Ops... Nao foi dessa.Tente de novo")
			
		elif proxima == perg[1]:
			if resposta == "a":
				print("Resposta certa")
			else:
				print("Ops... Nao foi dessa.Tente de novo")
		elif proxima == perg[2]:
			if resposta == "c":
				print("Resposta certa")
			else:
				print("Ops... Nao foi dessa.Tente de novo")
	
		elif proxima == perg[3]:
			if resposta == "c":
				print("Resposta certa")
			else:
				print("Ops... Nao foi dessa.Tente de novo")
			
		elif proxima == perg[4]:
			if resposta == "d":
				print("Resposta certa")
			else:
				print("Ops... Nao foi dessa.Tente de novo")
			
		elif proxima == perg[5]:
			if resposta == "b":
				print("Resposta certa")
			else:
				print("Ops... Nao foi dessa.Tente de novo")
			
		elif proxima == perg[6]:
			if resposta == "c":
				print("Resposta certa")
			else:
				print("Ops... Nao foi dessa.Tente de novo")
			
		elif proxima == perg[7]:
			if resposta == "d":
				print("Resposta certa")
			else:
				print("Ops... Nao foi dessa.Tente de novo")

		elif proxima == perg[8]:
			if resposta == "b":
				print("Resposta certa")
			else:
				print("Ops... Nao foi dessa.Tente de novo")
			
		elif proxima == perg[9]:
			if resposta == "a":
				print("Resposta certa")
			else:
				print("Ops... Nao foi dessa.Tente de novo")
		
		elif proxima == perg[10]:
			if resposta == "c":
				print("Resposta certa")
			else:
				print("Ops... Nao foi dessa.Tente de novo")
			
		elif proxima == perg[11]:
			if resposta == "d":
				print("Resposta certa")
			else:
				print("Ops... Nao foi dessa.Tente de novo")
		
		elif proxima == perg[12]:
			if resposta == "b":
				print("Resposta certa")
			else:
				print("Ops... Nao foi dessa.Tente de novo")

		elif proxima == perg[13]:
			if resposta == "a":
				print("Resposta certa")
			else:
				print("Ops... Nao foi dessa.Tente de novo")

		elif proxima == perg[14]:
			if resposta == "c":
				print("Resposta certa")
			else:
				print("Ops... Nao foi dessa.Tente de novo")
			
		elif proxima == perg[15]:
			if resposta == "b":
				print("Resposta certa")
			else:
				print("Ops... Nao foi dessa.Tente de novo")

		elif proxima == perg[16]:
			if resposta == "d":
				print("Resposta certa")
			else:
				print("Ops... Nao foi dessa.Tente de novo")
		elif proxima == perg[17]:
			if resposta == "c":
				print("Resposta certa")
			else:
				print("Ops... Nao foi dessa.Tente de novo")

		elif proxima == perg[18]:
			if resposta == "b":
				print("Resposta certa")
			else:
				print("Ops... Nao foi dessa.Tente de novo")

		elif proxima == perg[19]:
			if resposta == "d":
				print("Resposta certa")
			else:
				print("Ops... Nao foi dessa.Tente de novo")

		elif proxima == perg[20]:
			if resposta == "a":
				print("Resposta certa")
			else:
				print("Ops... Nao foi dessa.Tente de novo")
		else:
			print("desconhscido!")


#criar uma lista com as respostas corretas e e crir funcoes que retorne certo se a resposta estiver na lista e errado se a resposta nao estiver na lista 