# Flujo de Integración Continua (CI) - Proyecto Django

Este diagrama representa el proceso automatizado que ocurre cada vez que un desarrollador sube código al repositorio.

```mermaid
graph TD
    %% Inicio del proceso
    User[Desarrollador: jfloresm12] -- git push --> GitHub((Repo GitHub))

    %% Disparador de GitHub Actions
    GitHub -- Trigger --> Actions[GitHub Actions: Django CI]

    %% Fases del Job
    subgraph "Pipeline de CI (Servidor Ubuntu)"
        Step1[1. Checkout Code] --> Step2[2. Setup Python 3.10]
        Step2 --> Step3[3. Install Essential Dependencies]
        Step3 --> Step4[4. Run Automated Tests]
    end

    %% Resultados
    Step4 -- Exito --> Green[Status: PASS ✅]
    Step4 -- Falla --> Red[Status: FAIL ❌]

    %% Finalización
    Green --> Deploy[Listo para el Merge a Main]
    Red --> Fix[Notificar y Corregir Errores]
    Fix -.-> User
```
