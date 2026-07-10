# Projeto Simples de IA: Análise de Sentimentos
# Desenvolvido para classificação de textos baseados em palavras-chave emocionais

def analisar_sentimento(texto):
    texto = texto.lower()
    
    palavras_positivas = ['bom', 'ótimo', 'excelente', 'maravilhoso', 'gostei', 'ajudou', 'perfeito']
    palavras_negativas = ['ruim', 'péssimo', 'difícil', 'horrível', 'não gostei', 'erro', 'falha']
    
    score_positivo = sum(1 for palavra in palavras_positivas if palavra in texto)
    score_negativo = sum(1 for palavra in palavras_negativas if palavra in texto)
    
    if score_positivo > score_negativo:
        return "Positivo 😊"
    elif score_negativo > score_positivo:
        return "Negativo 🙁"
    else:
        return "Neutro 😐"

# Teste do modelo
if __name__ == "__main__":
    comentario = "O atendimento foi excelente e o sistema é muito bom!"
    resultado = analisar_sentimento(comentario)
    print(f"Texto: '{comentario}' -> Sentimento: {resultado}")
