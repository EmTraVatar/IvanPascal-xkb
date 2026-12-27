This document is a transcription in MD of document written by Ivan Pascal http://pascal.tsu.ru/other/xxkb/ - archived at : https://web.archive.org/web/20061011111447/http://pascal.tsu.ru/other/xxkb/ (the archiving dates range from 2004 to 2019).

The original document is written in Russian only, I used automatic translation by Copilot.

Any suggestions are welcome to improve transcription or translation.

[EmTra - Dec. 2026]

# XXKB Keyboard Layout Indicator and Switcher

This program, as its name suggests, is intended to indicate the current keyboard layout (Russian/Latin) and to switch between layouts.

The xxkb program is an add-on to the **XKB** "keyboard module". Unlike other similar programs, it does not load or manipulate any keyboard layouts itself. It only displays the state of **XKB** and changes that state using the standard **XKB** mechanisms. (Recall that **XKB** itself can hold up to four keyboard layouts simultaneously and switch between them immediately, without the help of external layout loaders.)

Despite its simplicity, xxkb has quite a few useful (and, in fact, unique) features:

- It remembers the current keyboard state for each application window and automatically restores it when the focus changes;
- An additional icon button appears on each window, serving as both an indicator and a switcher for that window;
- The keyboard layout can be switched either with the mouse or with the usual key (or key combination) defined in the **XKB** configuration. Thus, the switching key can easily be changed using **XKB**;
- If **XKB** has more than two groups (layouts), xxkb lets you select one of the alternative layouts for each application and subsequently switch only between the two selected layouts (as with ordinary Russian/Latin switching);
- All these features work with practically any (!) window manager.

Further details can be found in the [README_ru](./README_ru) / [README_en](./README_en) and [CHANGES_ru](./CHANGES_ru) / [CHANGES_en](./CHANGES_en) files.

Also read the instructions ["How to use more than two keyboard layouts with xxkb"](./3gr.md).

Download:

- [xxkb-1.5.1.tgz](./xxkb-1.5.1.tgz) (xxkb-1.5 with bug fixed)
- [xxkb-1.6.1.tgz](./xxkb-1.6.1.tgz) (xxkb-1.6 with corrected Imakefile)
- [xxkb-1.8.tgz](./xxkb-1.8.tgz)
- [xxkb-1.9.tgz](./xxkb-1.9.tgz)
- [xxkb-1.10.tgz](./xxkb-1.10.tgz)

[EmTra - Dec. 2026] \
Links to the source code in the repository:
- [xxkb-1.5.1.tgz](xxkb-1.5.1) (xxkb-1.5 with bug fixed)
- [xxkb-1.6.1.tgz](xxkb-1.6.1) (xxkb-1.6 with corrected Imakefile)
- [xxkb-1.8.tgz](xxkb-1.8)
- [xxkb-1.9.tgz](xxkb-1.9)
- [xxkb-1.10.tgz](xxkb-1.10)