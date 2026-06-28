# 🛡️ Log Analyzer & Incident Response Alert System

Un script automatizado en Python diseñado para monitorear archivos de registro del sistema (`syslogs` / `auth.log`) en entornos Linux. Detecta patrones de ataques de fuerza bruta por SSH en tiempo real y genera alertas automatizadas.

## 🚀 Características
- **Monitoreo en Tiempo Real:** Analiza flujos de logs buscando anomalías.
- **Detección de Fuerza Bruta:** Identifica múltiples intentos de inicio de sesión fallidos (`Failed password`) mapeados por dirección IP.
- **Sistema de Alertas:** Genera reportes inmediatos en un archivo de auditoría (`alerts.txt`) cuando una IP supera el umbral de intentos permitido.
- **Arquitectura Extensible:** Preparado para integrar webhooks de Discord/Telegram o comandos de bloqueo mediante `iptables` / `UFW`.

## 🛠️ Tecnologías Utilizadas
- **S.O:** Linux (Ubuntu/Debian)
- **Lenguaje:** Python 3.x
- **Módulos Core:** `re` (Expresiones Regulares), `collections` (Estructuras de datos eficientes).

## 💻 Cómo Probarlo
1. Clona este repositorio:
   ```bash
   git clone [https://github.com/TU_USUARIO/log-analyzer.git](https://github.com/xxsamixx3223/log-analyzer.git)
   cd log-analyzer
