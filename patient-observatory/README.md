# Patient Observatory

**[English](#english) · [Italiano](#italiano) · [Español](#español)**

[Download the diary](https://github.com/OSRPC/open-parkinsons-research/raw/refs/heads/main/patient-observatory/index.html) · [View the file on GitHub](index.html) · [Research updates](../updates/README.md)

## English

**How many days this week was it hard to make yourself heard?** Tap a number from 0 to 7 or skip the question. Answer the same questions each week to see what has changed. You can take a break, change an answer and review your week before saving.

### Start with a private diary

1. Download [index.html](index.html) using **Download raw file** on GitHub. Open the downloaded file in a modern browser that supports JavaScript. If you see code, save the file as `index.html` and open the saved copy. The diary works offline. Links to research open external websites.
2. Choose your language or use **Aa** for larger text. Select the week ending on Sunday. Count each day once, even if the difficulty happened several times. **0** means no days. **Skip** leaves the answer blank.
3. Check your answers and save the week. By default, records disappear when you reload or close the tab. Choose **Keep on device** for encrypted storage and set a passphrase you will remember. Only recorded weeks and your current research priority are saved. Drafts and quiz answers are temporary.
4. In **My trends**, choose one symptom and 4, 12 or 52 weeks. The chart ends at the latest week you recorded. A dash means missing information. You can print this view for a visit or go back and edit a week.
5. In **My data**, download an encrypted backup or export a readable CSV. A CSV or printout contains private information. Keep it safe. You can delete individual weeks or erase the diary. Erasing leaves downloaded copies intact.

**Try it first with made-up answers.** Some mobile file viewers, private tabs and browser settings prevent saving or running local files. Check that you can unlock a test week after reopening the same file in the same browser. Clearing browser data or moving the file can make entries unavailable. There is no passphrase reset. To recover an encrypted backup, open an empty diary, select **My data**, restore the backup and choose **Keep on device** again.

### What the diary shows

The eight questions cover speech, walking, tremor, stiffness, sleep, fatigue, mood and independence. This is an original, unvalidated diary. It describes days when you noticed difficulties. It cannot measure disease progression or tell you whether a treatment works. Speak to your care team about changes that concern you.

**Community** demonstrates how groups could compare their first and fourth weeks. All group figures in this version are invented. Your choice of a research priority stays in your diary. The **Research quiz** has four questions with feedback and links to the evidence.

**No sign-up, name, email, country or location is requested.** This file sends no answers to the project. Never upload a diary, backup, screenshot with answers or contact information to GitHub. To help improve the questions, [suggest a clearer phrase or a missing topic](../CONTRIBUTING.md) without sharing personal health details.

## Italiano

Scarica [index.html](index.html) con **Download raw file**, apri il file salvato nel browser e scegli **IT**. Con **Aa** puoi ingrandire il testo. Non servono nome, email, paese o registrazione.

- Seleziona la settimana da lunedì a domenica. Per ogni difficoltà indica in quanti giorni si è verificata, da 0 a 7. **Salta** lascia la risposta vuota. Rivedi e salva la settimana.
- Per conservare le settimane dopo la chiusura scegli **Conserva sul dispositivo** e imposta una frase segreta. Prova prima con dati inventati. Salva una copia cifrata. La frase segreta non si può recuperare. Il CSV è in chiaro.
- In **Andamento** puoi consultare e stampare lo storico. **Comunità** usa dati inventati. La tua preferenza di ricerca resta nel diario. Il quiz spiega le risposte.

Le domande non sono validate clinicamente. Il diario descrive le difficoltà che riferisci e non può determinare la progressione del Parkinson. Per dubbi rivolgiti al medico. Non pubblicare su GitHub dati sanitari, contatti o copie del diario.

## Español

Descarga [index.html](index.html) con **Download raw file**, abre el archivo guardado en el navegador y selecciona **ES**. Usa **Aa** para ampliar el texto. No se pide nombre, correo, país ni registro.

- Elige la semana de lunes a domingo. Para cada dificultad indica cuántos días la tuviste, de 0 a 7. **Omitir** deja la respuesta en blanco. Revisa y guarda la semana.
- Para conservar las semanas al cerrar la pestaña, elige **Guardar en el dispositivo** y crea una frase de acceso. Prueba primero con datos ficticios. Guarda una copia cifrada. La frase de acceso no se puede recuperar. El CSV se guarda sin cifrar.
- En **Evolución** puedes consultar e imprimir tu historial. **Comunidad** usa datos ficticios. Tu prioridad de investigación queda en el diario. El cuestionario explica las respuestas.

Las preguntas no se han validado clínicamente. El diario recoge las dificultades que señalas y no permite determinar la progresión del párkinson. Consulta con tu equipo médico si tienes dudas. No publiques datos médicos, contactos ni copias del diario en GitHub.

## For contributors

[Parkinson’s UK on keeping a diary](https://www.parkinsons.org.uk/magazine/tips/using-diary-monitor-your-parkinsons) · [Parkinson’s Foundation on OFF time](https://www.parkinson.org/library/fact-sheets/managing-off-time) · [Quiz reading](../updates/2026-12-14.md)

The [optional pilot](pilot/README.md) is separate development code for testing email access and consent-based group reporting with artificial data. **Enrolment is closed.** The standalone diary has no connection to that service.

Run `node --test test-diary.mjs` with Node.js 22 or later from this directory. The [MIT licence](LICENSE) covers the software in this directory. Original documentation and editorial material follow the [project content licence](../LICENSE.md).
