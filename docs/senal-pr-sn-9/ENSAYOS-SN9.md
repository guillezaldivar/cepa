# Suite de ensayos de lanzadores de PR-SN-9 — resultado (2027-01-01)

Corrida contra una copia del paquete de preparación construido (raíz
`a749652e0f94bf3af9d5b96f3e44ba857d08995beaa4d22a5960958a61d93ebd`,
72 ficheros), en el PC, con `python.exe` (ver incidencia 2).

- **Secciones A (arranque), B (corrida) y C (juicio/cerrojos): 36 ensayos
  OK, 0 MAL** — registro completo en `resultados/ensayos/ensayos_stdout.txt`.
  Incluye A5b: otra copia del lanzador CON orden expresa corre la copia
  verificada del paquete y se detiene en el cerrojo del revelado
  («sin confirmacion-revelado.json…»), no en el de arranque.
- **Sección F (demanda, independiente del panel): 9/9 OK** (F1, F1b, F2–F8),
  ejecutada por separado con las propias funciones de la suite;
  resultado en `resultados/ensayos/ensayos_demanda_resultado.json`.
- **Secciones D (R2) y de margen: NO ejecutables con el panel real.** La
  suite las interrumpe: el propio lanzador de jueces imprime «PANEL
  INSUFICIENTE: 6 titulares, 1 suplentes; el juicio no se lanza (puerta
  de panel)» — la puerta prerregistrada funcionando — y el lector de la
  suite no encuentra `juicio_resultado.json` (FileNotFoundError, salida 1).
  Es la consecuencia directa del resultado verdadero de la cualificación
  (7/10 a 6/6; panel exigible no alcanzado por un suplente), no un fallo
  del aparato: esas secciones presuponen un panel exigible para ensayar
  sustituciones y márgenes del juicio. Si Eve falla ampliar la escalera
  y el panel pasa a ser exigible, las secciones D y de margen se correrán
  entonces contra el paquete que ella confirme.

## Incidencias de la propia suite

1. La primera corrida de la suite (bajo `pythonw`) marcó A5b como MAL:
   artefacto del intérprete sin consola — el proceso nieto (la copia
   verificada re-ejecutada) pierde su salida y el ensayo no ve el texto
   del cerrojo del revelado. Reproducido a mano: con `python.exe` la
   misma caja da salida 3 con el mensaje del revelado, como debe. La
   suite se corrió de nuevo entera con `python.exe`: 36 OK, 0 MAL.
2. El primer ensamblado del paquete salió con 61 ficheros y barrido
   limpio pero sin el material plano del canario en
   `resultados/canario/` (material_M09/M10/M11, integridad, puertas,
   medición, mapa, verdades y registro de presentación), que la suite
   necesita dentro de la caja: se trajo del PC en plano (patrón de SN-8)
   y el paquete se reconstruyó: 72 ficheros, raíz
   `a749652e…3ebd`, barrido limpio. La primera raíz
   (`06ac6aba…a6b`, 61 ficheros) queda como histórica; la buena es la
   segunda.
3. El primer barrido del constructor se disparó con falsos positivos en
   todos los ficheros porque la cifra prohibida llegó vacía (la clave de
   OpenRouter no tiene límite: no hay «saldo»; la cifra privada análoga
   es el uso acumulado). El barrido bueno se hizo contra esa cifra
   (completa y redondeada), pasada como argumento y nunca escrita en
   ningún fichero del paquete.
