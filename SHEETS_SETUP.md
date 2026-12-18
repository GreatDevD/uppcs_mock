# Connecting the Google Sheet

The site saves every attempt to a Google Sheet and reads the progress board from it. This takes about 5 minutes, once.

## 1. Create the sheet

Go to https://sheets.new and name the sheet, for example **UPPCS Progress**.

## 2. Add the script

1. In the sheet, open **Extensions → Apps Script**.
2. Delete everything in `Code.gs`, then paste the full contents of [`google-apps-script/Code.gs`](google-apps-script/Code.gs) from this repository.
3. Click **Save**.

## 3. Deploy it as a web app

1. Click **Deploy → New deployment**.
2. Click the gear icon next to "Select type" and choose **Web app**.
3. Set:
   - **Execute as:** Me
   - **Who has access:** Anyone
4. Click **Deploy**. Google will ask you to authorise the script. Choose your account, then **Advanced → Go to (project name) → Allow**. The warning appears because the script is your own and not verified by Google.
5. Copy the **Web app URL**. It ends in `/exec`.

## 4. Put the URL in the repository

Edit `config.json` in this repository:

```json
{
  "sheetsUrl": "https://script.google.com/macros/s/XXXXXXXX/exec"
}
```

Commit the change. Then open the site, go to **Settings** and press **Check connection**.

## What appears in the sheet

The script creates two tabs on the first save:

| Tab | One row per | Columns include |
|---|---|---|
| **Attempts** | attempt | date, person, test, type, attempt number, score, correct, wrong, unanswered, accuracy, time taken |
| **Responses** | question of every attempt | person, question number, type, subject, answer chosen, correct answer, status, marked for review, time spent |

You can sort, filter and make charts in these tabs. Do not rename the tabs or the header row, because the site reads them.

## If you change the script later

Use **Deploy → Manage deployments → Edit (pencil) → Version: New version → Deploy**. This keeps the same URL. A **New deployment** creates a new URL, which would then need to go into `config.json` again.

## Good to know

- The web app URL is in a public repository. Anyone who finds it could add rows to the sheet, but they cannot read or change your Google account. If that ever happens, create a new deployment and update `config.json`.
- If the sheet cannot be reached, for example offline, the attempt stays on that device and is sent automatically the next time the site opens.
