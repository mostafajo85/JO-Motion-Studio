# Package acquisition · JO Motion Studio 1.3.0

The public user starts with **one file**: `01_Setup_Master_Prompt_V1.3.md`. Everything else is in one payload archive, which the Setup Director fetches and verifies.

## Artifacts

| Artifact | Who gets it | Contents |
|---|---|---|
| `01_Setup_Master_Prompt_V1.3.md` | the user (the only download) | instructions + embedded release manifest (payload name, SHA-256, inner package hashes, configured source) |
| `JO-Motion-Studio-Payload-v1.3.0.zip` | fetched during setup | Starter Kit 1.1.2 ZIP, Skill 1.0.2 ZIP, Production Master Prompt V1.3, Arabic guides, documentation, licenses, `RELEASE_MANIFEST.json`, `SHA256SUMS.txt` |
| `RELEASE_MANIFEST.json` (public copy) | optional, hosted by the maintainer | the same manifest, for checking which release is current |

The Setup prompt is **not** inside the payload. That keeps the checksums non-circular: the prompt embeds the payload hash, and the payload never needs the prompt's hash.

## How the Setup Director acquires the payload (stage S1)

1. Read the embedded manifest block `JO-RELEASE-MANIFEST`.
2. If `source.configured` is `true`, propose a download folder inside a user-approved JO Motion Studio home folder. With approval, download `source.archiveUrl` using the OS tool:
   - Windows: `curl.exe -L --fail -o` or `Invoke-WebRequest -OutFile`;
   - macOS and Linux: `curl -L --fail -o` or `wget -O`.
3. If `source.configured` is `false`, the download is blocked, or the file fails verification: ask the user to download the payload manually from the maintainer's official page and give its local path. The Director never guesses or searches the disk for it.
4. Verify the SHA-256 **before** extracting:
   - Windows: `Get-FileHash -Algorithm SHA256`;
   - macOS: `shasum -a 256`;
   - Linux: `sha256sum`.

   A mismatch means stop. Google Drive may return an HTML warning or permission page instead of the ZIP, which shows up as a hash mismatch → manual fallback.
5. List the archive. Reject absolute paths, `..`, links and unexpected top folders. Extract it to `<home>/release/`.
6. Check every file against the payload's `SHA256SUMS.txt`, and the two inner package ZIPs against the embedded manifest hashes.
7. Continue with installation.

## Supported source types (maintainer-configured only)

| Method | What the maintainer sets | Notes |
|---|---|---|
| `direct` | `archiveUrl` (https) | Any static host that serves the exact bytes |
| `github` | `githubRepo`, `githubTag` | URL becomes `https://github.com/<repo>/releases/download/<tag>/<file>` |
| `gdrive` | `googleDriveFileId` | URL becomes `https://drive.google.com/uc?export=download&id=<id>`; file shared as "anyone with the link"; may still need the manual route |
| `manual` | `releasePage` (optional) | The user downloads it themselves; the Director only verifies |

## Maintainer workflow

1. Upload `JO-Motion-Studio-Payload-v1.3.0.zip` unchanged.
2. Configure the Setup prompt (and the public manifest) with the source, for example:
   `python3 maintainer/configure_release.py --setup 01_Setup_Master_Prompt_V1.3.md --manifest RELEASE_MANIFEST.json --github owner/repo --tag v1.3.0`
   or `--gdrive <file-id>`, `--url https://…`, `--manual https://…`.
   The tool refuses non-HTTPS URLs and checks the payload hash it embeds. It changes only the `source` block and leaves every checksum intact.
3. Test one download on a clean machine (`CLEAN_MACHINE_ACCEPTANCE_CHECKLIST.md`), then publish the Setup prompt.

As shipped, **no source is configured** (`configured: false`). Until the maintainer runs the tool, setup uses the manual route.
