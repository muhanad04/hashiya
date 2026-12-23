# File upload

Choosing a file or photo, sending it, and knowing that it arrived.

## Choose

- One file with other fields: send them together in one form.
- Many or very large files: upload each by itself, straight to storage with a signed address, and send the form with the resulting IDs. Use [tus](https://tus.io/) or `uppy` when a broken connection must continue from where it stopped.

## Build on

`<input type="file" accept="image/*">` with a real label. A drop area is an addition to it, never a replacement. Leave out `capture` unless the camera is the only sensible source, because it hides the photo library.

## Before sending

- **Say the limits beside the field,** and check size and type as soon as a file is chosen. A server or proxy that refuses a big file often just cuts the connection, so the page can only say "connection lost" and the person tries the same file again.
- **Make photos smaller first.** A phone photo is 3 to 12 MB, and the page usually needs 300 KB. `createImageBitmap(file)`, draw at 2,000 px on the long side, `canvas.toBlob('image/jpeg', 0.85)`. This also removes the hidden data, which can hold the place where the photo was taken. Remove it on the server too.
- **HEIC** from an iPhone opens only in Safari. If `createImageBitmap` fails, send the original and convert it on the server, or say which formats work.
- Show a preview with `URL.createObjectURL`, and revoke it when it is replaced.

## While sending

| Moment | What must be true |
|---|---|
| Sending | Real progress from `XMLHttpRequest.upload.onprogress`. `fetch` cannot report it |
| Bytes sent, no answer yet | "Saving", with Stop still there |
| Nothing moves for 20 to 30 seconds | Stop waiting and say so. A total time limit is wrong here, since a slow phone may need minutes. Restart a timer on each progress event |
| The person edits the form meanwhile | Fields are read-only, or the edits survive the reset |
| The person leaves | `beforeunload` warns, only while something is unsent |

## The answer

- A repeat after a lost answer must not store the file twice. Send an [idempotency key](../engineering/reliability.md) made when the file was chosen.
- Success is the ID in the body, not any 2xx. An expired session often redirects to a sign-in page that answers 200.
- Show the server's own reason for a 400, 413 or 422 beside the field it is about. "Try again" is right only when trying again can work.
- After a failure, the file and the text stay. A file input cannot be filled from script, so do not clear it or draw it again.

## On the server

Limit the size while reading. Decide the type from the bytes. Give it a new name, and serve it from another domain or as a download. See [security](../engineering/security.md).

## Accept when

- [ ] A 25 MB photo is made smaller, or refused with its size and the limit before anything is sent.
- [ ] With the server silent, the page stops waiting by itself and the form is usable again.
- [ ] With the answer dropped and the form sent again, one file exists.
- [ ] The stored photo has no GPS data.
- [ ] It works with the keyboard, with the camera and by dropping a file.

## Sources

[OWASP: File upload](https://cheatsheetseries.owasp.org/cheatsheets/File_Upload_Cheat_Sheet.html) · [MDN: input type=file](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/input/file) · [MDN: createImageBitmap](https://developer.mozilla.org/en-US/docs/Web/API/Window/createImageBitmap). The waiting time and the picture size are starting values.
