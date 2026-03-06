# 🚀 Edge Computer: Agente Inteligente de Borda com TV Box
Este projeto transforma uma TV Box em um gateway de computação de borda inteligente. Utilizando Python e Flask, o sistema monitora métricas críticas de hardware, detecta anomalias em tempo real e decide autonomamente se os dados devem ser processados localmente ou enviados para a nuvem para análise profunda.

# 🧠 Inteligência de Borda (Edge Decision)
Diferente de sistemas IoT tradicionais que sobrecarregam a rede, este agente implementa o conceito de Fábrica Cognitiva. O sistema utiliza um motor de decisão que avalia o contexto operacional:

LOCAL_ONLY: Sistema operando em parâmetros normais; os dados são apenas registrados localmente para economizar banda e energia.

SEND_TO_CLOUD: Detectada uma anomalia (ex: CPU > 80% ou RAM > 85%); o sistema prioriza o envio para a nuvem para diagnóstico avançado.

WAIT_NETWORK: Latência alta detectada (> 120ms); o sistema armazena os dados no buffer local (edge_log.json) para evitar perda de informação.

# 🛠️ Funcionalidades Técnicas
Monitoramento Multicore: Captura detalhada de uso de CPU por núcleo, memória RAM e tráfego de rede (bytes enviados/recebidos).

Análise de Latência: Testes ativos de conectividade (ICMP ping) integrados à lógica de decisão.

API REST: Interface para consulta de status em tempo real através dos endpoints /status e /health.

Logging Persistente: Registro de eventos em formato JSON para auditoria e governança de dados.

# 🔌 API Endpoints
GET /status: Retorna o estado atual do sistema, incluindo métricas, alertas ativos e a decisão de borda tomada pelo algoritmo.

GET /health: Endpoint simples para verificação de disponibilidade do serviço.

# 📂 Estrutura do Código
metrics.py: Script principal de coleta, análise de anomalias e decisão autônoma.

edge_api.py: Servidor Flask que expõe a inteligência de borda para a rede.

edge_log.json: Banco de dados local em formato de log para rastreabilidade.

## Arquitetura do Sistema:
![system_architeture](https://github.com/user-attachments/assets/ad09d3ff-9878-4674-9797-39f33c2d2973)

## Explicação dos Módulos
Abaixo, detalho como cada parte do seu código reflete os conceitos avançados de Inteligência Operacional Distribuída:

1. Módulo de Percepção e Monitoramento (metrics.py)
Este módulo representa a Camada de Percepção da IoT.

Função: Utiliza a biblioteca psutil para "sentir" o estado do hardware (CPU, RAM, Rede).

Diferencial: Ao monitorar a CPU por núcleo (percpu=True), você permite uma análise granular, essencial para identificar processos específicos que podem estar causando gargalos térmicos na TV Box.

2. Motor de Análise e Decisão (Edge Intelligence)
Inserido dentro do metrics.py, este é o "cérebro" do Agente Inteligente.

Detecção de Anomalias: A função anomaly(data) atua como um sistema de monitoramento de integridade, identificando padrões fora do normal.

Lógica de Decisão: A função edge_decision(alerts, data) implementa a inteligência operacional. Ela decide o destino do dado baseada na latência da rede, um dos maiores desafios da IoT contemporânea. Se a rede está lenta, o sistema armazena localmente para garantir a confiabilidade.

3. Camada de Comunicação e Gateway (edge_api.py)
Este módulo transforma o dispositivo em um Gateway de Borda.

Flask & API REST: Ao expor os dados via HTTP/JSON, você garante a interoperabilidade, permitindo que qualquer dashboard ou sistema de nível superior (Nuvem ou Negócios) consuma os dados de forma padronizada.

Escalabilidade: Como o processamento pesado de detecção de anomalias já foi feito localmente, o servidor Flask entrega apenas o "insight" (o alerta), reduzindo drasticamente o consumo de banda.

4. Governança e Persistência (edge_log.json)
Responsável pela Sustentabilidade e Ética Digital.

Log JSON: O uso de arquivos estruturados garante que todas as decisões automatizadas sejam auditáveis e transparentes. Em um cenário industrial real, este log serve para prestar contas sobre por que uma máquina foi interrompida ou por que um alerta foi disparado.
