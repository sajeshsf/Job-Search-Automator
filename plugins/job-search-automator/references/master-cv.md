# Master CV handling

Every skill that needs the master CV follows these rules. The CV and its link are private: never write either into the plugin folder or any repository. The CV is kept in the user's Google Drive so that scheduled Claude in Chrome shortcuts, which have only the browser, can open it.

## Where the CV comes from
The user provides the master CV in the chat, in one of two ways:
- **Uploaded file** (PDF or another document): save a copy to `Job Search Automator/Master CV/` in My Drive (see `drive-layout.md`), keeping the original file name and type (create the folders if needed). Write the new file's Drive link to `cv_drive_link` in the user settings (see `config.md`). If the upload cannot be saved to Drive, use the file for this session only and tell the user that scheduled runs need the CV in Drive: ask them to upload it there and attach it from Drive.
- **Attached from Google Drive** (a Drive file or link): store only the link, in `cv_drive_link` in the user settings. Never copy the file, and never save its contents anywhere. Fetch it fresh every time.

The newest CV attached always replaces the stored link. Never delete an older CV file from Drive. Tell the user in one line which CV is now stored.

## Interactive runs (the user is present)
1. If the user attached a CV in this conversation, store it as above and use it.
2. Otherwise, if `cv_drive_link` is set, use the stored CV without asking, and say in one line which file it is and that attaching a new one replaces it.
3. Otherwise, ask the user to upload the master CV or attach it from Google Drive, and wait.

## Unattended runs (scheduled tasks)
1. If `cv_drive_link` is set, fetch the file through the Google Drive connector on every run.
2. Otherwise, or if the fetch fails, notify that no master CV is stored or it could not be read, and that the user should attach one in an interactive session. Then stop.

Older versions kept a local copy at `~/.job-search-automator/master-cv.*`. If such a file exists and `cv_drive_link` is not set, in an interactive session offer to save it to Drive as above. Never read it in an unattended run.

## Reading
Read the CV in full once per run and keep it in context. For a PDF, also look at the rendered page so the layout is understood.

Also read `profile.md` when it has real values (not `TBD`): the user's target roles, preferences and dealbreakers. In a chat without Drive, use the CV the user attaches or pastes and store nothing.
