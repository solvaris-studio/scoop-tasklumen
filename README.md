# scoop-tasklumen

A [Scoop](https://scoop.sh) bucket for [Tasklumen](https://github.com/solvaris-studio/tasklumen), a task manager for Windows that says in one sentence what is slowing the PC down.

The files of Tasklumen have no code signature yet. **If Smart App Control is on, it will probably not start**: please wait for a signed version, and do not turn the protection off for it. [More about that](https://github.com/solvaris-studio/tasklumen/blob/main/docs/INSTALL.md#the-first-start)

## Install

```powershell
scoop bucket add tasklumen https://github.com/solvaris-studio/scoop-tasklumen
scoop install tasklumen/tasklumen
```

Then start **Tasklumen** from the Start menu, under *Scoop Apps*. The command line is `tl`; it says what it can do. Scoop has another program with that name, the compiler `tl` of the Teal language: if you have both, the one you installed last wins.

This is the copy for one user, without the optional service of Tasklumen, and it cannot open in place of Windows Task Manager. For these, use setup from the [releases](https://github.com/solvaris-studio/tasklumen/releases).

## Update

```powershell
scoop update
scoop update tasklumen
```

Close Tasklumen first, also its icon beside the clock: Scoop skips a program that is running. This copy does not update itself, it only says when there is a new version.

## Uninstall

```powershell
scoop uninstall tasklumen
```

This also removes the entry that starts Tasklumen with Windows, if you had turned that on. Your settings and the history stay in `%LOCALAPPDATA%\Tasklumen`. Delete that folder if you do not want them any more; a copy that setup installed uses the same one.

## Where the versions come from

From the [releases of Tasklumen](https://github.com/solvaris-studio/tasklumen/releases). A scheduled workflow looks for a new one and opens a pull request with its SHA-256, after it has compared the downloaded files with `SHA256SUMS.txt` and with GitHub's statement of where they were built. Another one installs and uninstalls the new version with Scoop on x64 and ARM64. A person merges it.

Problems with the app belong into [its issues](https://github.com/solvaris-studio/tasklumen/issues), problems with the installation into the [issues here](https://github.com/solvaris-studio/scoop-tasklumen/issues).

Most of this bucket and of Tasklumen is written with AI tools. One person decides what goes in and answers for it.

## License

[MIT](LICENSE-MIT) or [Apache-2.0](LICENSE-APACHE), at your option, like Tasklumen itself.
<!-- solvaris-links:start -->

---

<p align="center">
  <b>Made by Solvaris</b><br>
  <a href="https://solvaris-website.pages.dev/">More apps, games and extensions</a>
</p>

<p align="center">
  <a href="https://www.youtube.com/@solvaris-studio"><img src="https://img.shields.io/badge/YouTube-FF0000?logo=youtube&amp;logoColor=white" alt="YouTube"></a>
  <a href="https://www.instagram.com/sol.varis/"><img src="https://img.shields.io/badge/Instagram-E4405F?logo=instagram&amp;logoColor=white" alt="Instagram"></a>
  <a href="https://www.tiktok.com/@solvaris1"><img src="https://img.shields.io/badge/TikTok-000000?logo=tiktok&amp;logoColor=white" alt="TikTok"></a>
</p>

<p align="center">
  This project is free. If it helps you, you can support its development:
</p>

<p align="center">
  <a href="https://ko-fi.com/solvaris1"><img src="https://img.shields.io/badge/Ko--fi-FF5E5B?logo=kofi&amp;logoColor=white" alt="Ko-fi"></a>
  <a href="https://buymeacoffee.com/solvaris"><img src="https://img.shields.io/badge/Buy%20Me%20a%20Coffee-FFDD00?logo=buymeacoffee&amp;logoColor=black" alt="Buy Me a Coffee"></a>
  <a href="https://www.patreon.com/c/Solvaris"><img src="https://img.shields.io/badge/Patreon-FF424D?logo=patreon&amp;logoColor=white" alt="Patreon"></a>
</p>

<!-- solvaris-links:end -->
