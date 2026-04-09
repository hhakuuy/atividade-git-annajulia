interesse = input(
    "Qual é o seu interesse principal? (tecnologia/artes/ciência):").lower()
experiencia = input(
    "Qual é o seu nível de experiência? (iniciante/intermediario/avancado):").lower()

if interesse == "tecnologia":
    if experiencia == "iniciante":
        curso_recomendado = "Introdução à programação"
    elif experiencia == "intermediario":
        curso_recomendado = "Desenvolvimento web"
    else:
        curso_recomendado = "Inteligência artificial avançada"
elif interesse == "artes":
    if experiencia == "iniciante":
        curso_recomendado = "Fundamentos do desenho"
    elif experiencia == "intermediario":
        curso_recomendado = "Técnicas de pintura"
    else:
        curso_recomendado = "História da arte moderna"
else:  # ciências
    if experiencia == "iniciante":
        curso_recomendado = "Ciências para todos"
    elif experiencia == "intermediario":
        curso_recomendado = "Química experimental"
    else:
        curso_recomendado = "Física teórica"

print(f"curso recomendado: {curso_recomendado}")
