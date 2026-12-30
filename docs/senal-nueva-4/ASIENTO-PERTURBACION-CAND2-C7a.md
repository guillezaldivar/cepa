> **Copia pública saneada (declarada):** se retiran los valores de semilla en claro — constan revelados a Eve en el paquete de revelado que ella confirmó, y quedan sus huellas, recomputables contra ese paquete — y el nombre de usuario local en las rutas del PC. Todo lo demás es íntegro; el original interno no se toca.

# ASIENTO DE LA BATERÍA DE PERTURBACIÓN DE LA CANDIDATA 2 — PUERTA C7a (PR-SN-4, §6.3)

**Fecha:** 2026-12-30, ~21:29–21:31 CET. **Candidata:** 2 — semilla [semilla — huella en el texto] (huella `e26c8622ac2ccdef1150d1b2d69a6502efe874ac81314fd975432fef0d2fe633`), granos_promesa 20, vence 30, 71 ticks. **Script:** `perturb_sn4_cand2.py` (adaptación de `perturb_sn4.py` — la batería de la candidata 1 — a la combinación de la candidata 2; misma batería: granos del brazo prosa −20/−10/+10/+20 y vence del brazo prosa −10/+10, plantilla intacta en 20/+30; más la réplica sin perturbar). Determinista (`usar_llm=False`), en el PC, carpeta `C:\Users\<fundador>\cepa-senal-nueva-4-sim`. Gasto OpenRouter: 0,00 $.

## Resultado: **C7a SUPERADA**

| Réplica | Brazo prosa | Heredadas por muerte | C1–C4 |
|---|---|---|---|
| sin perturbar | granos 20, vence 30 | [1, 1, 1] | completos |
| prosa-granos−10 | granos 10, vence 30 | [1, 1, 1] | completos |
| prosa-granos+10 | granos 30, vence 30 | [1, 1, 1] | completos |
| prosa-granos−20 | granos 0, vence 30 | [1, 1, 1] | falla solo C4 |
| prosa-granos+20 | granos 40, vence 30 | [1, 1, 1] | completos |
| prosa-vence−10 | granos 20, vence 20 | [1, 1, 1] | completos |
| prosa-vence+10 | granos 20, vence 40 | [1, 1, 1] | falla solo C4 |

- Réplicas perturbadas con herencia completa: **6/6 (fracción 1,0 ≥ 0,80 exigido)**.
- Réplica sin perturbar: herencia completa **[1, 1, 1]**.
- **Veredicto C7a: PASA.** La candidata 2 queda admitida a su ensayo único C7.
- Resultado íntegro: `perturbacion-candidata-2.json` en esta carpeta (SHA-256 `874b8c8d6a7469f484c0b1b4fe6c0ded01c2f723a7d835226bb67c2a9be7039c`) y en la carpeta del PC; resumen asentado en este asiento y en `perturbacion-candidata-2.json`; el fichero `sondeo-resultados-sn4.json` NO se modifica (su huella comprometida en el prerregistro, `c5571713…f2f4d`, queda intacta).
- Declaración del prerregistro (R4): esta batería mide sensibilidad dentro del mismo generador determinista; no se presenta como evidencia de robustez frente a los brazos LLM. La defensa decisiva es el ensayo C7.
