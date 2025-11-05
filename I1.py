cvss_score=7.8
if cvss_score>=9.0:
	categoria="Risco Crítico"
	recomendacao="Ação imediata: aplicar mitigação/patch e bloquear vetores de exploração"
elif cvss_score>=7.0 and cvss_score <9.0:
	categoria="Risco Alto"
	recomendacao="Priorizar correção e testes; reduzir exposição até o patch."
elif cvss_score>=4.0 and cvss_score <7.0:
	categoria="Risco Médio"
	recomendacao="Planejar correção, monitorar e mitigar conforme necessário."
else:
	categoria="Risco Baixo"
	recomendacao="Avaliar e agendar correção quando puder"
print (f"Categoria: {categoria}")
print (f"Recomendação: {recomendacao}")