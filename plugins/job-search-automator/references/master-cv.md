# Master CV handling

Every skill that needs the master CV follows these rules. The CV and its link are private: never write either into the plugin folder or any repository.

## Where the CV comes from
The user provides the master CV in the chat, in one of two ways:
- **Uploaded file** (PDF or another document): save a private copy to `~/.job-search-automator/master-cv.<ext>` (keep the original extension, such as `.pdf`). Delete any other `master-cv.*` file there, and remove `cv_drive_link` from `~/.job-search-automator/config.json` if present.
- **Attached from Google Drive** (a Drive file or link): write the file's Drive link to `cv_drive_link` in `~/.job-search-automator/config.json` (create the file and folder if needed, keep every other key). Delete any `~/.job-search-automator/master-cv.*` copy. Do not store the file's contents; fetch it fresh every time.

The newest CV attached always replaces whichever one was stored. Tell the user in one line which kind was stored.

## Interactive runs (the user is present)
1. If the user attached a CV in this conversation, store it as above and use it.
2. Otherwise, if a stored CV exists, ask: "Use your stored master CV (<file name or Drive link>, saved <date>), or attach a new one?" Wait for the answer.
3. Otherwise, ask the user to upload the master CV or attach it from Google Drive, and wait.

## Unattended runs (scheduled tasks)
1. If `cv_drive_link` is set in the config, fetch the file through the Google Drive connector on every run.
2. Otherwise, if `~/.job-search-automator/master-cv.*` exists, read it.
3. Otherwise, or if the read fails, send a push notification saying no master CV is stored and the user should attach one in an interactive session, then stop.

## Reading
Read the CV in full once per run and keep it in context. For a PDF, also look at the rendered page so layout is understood.
