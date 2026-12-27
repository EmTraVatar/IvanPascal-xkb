This document is a transcription in MD of document written by Ivan Pascal http://pascal.tsu.ru/other/xxkb/3gr.html - archived at : https://web.archive.org/web/20061011112821/http://pascal.tsu.ru/other/xxkb/3gr.html (the archiving dates range from 2004 to 2019).

The original document is written in Russian only, I used automatic translation by Copilot.

Any suggestions are welcome to improve transcription or translation.

[EmTra - Dec. 2026]

# How to Use More Than Two Keyboard Layouts with xxkb

One of the problems when adding Russian-language support to X is that some applications (the "proper" ones) accept Russian letters normally when they are encoded in the keyboard layout using two-byte keysyms, such as `Cyrillic_A`, `Cyrillic_BE`, etc., while others (the "improper" ones) understand only single-byte codes (the ones used by `xmodmap`).

Attempts to make all applications work with the same keyboard layout are not always successful.

There is, however, a fairly simple solution: keep two "Russian" layouts in the system, one for "proper" programs and one for "improper" programs. The inconvenience is that, together with the Latin layout, this makes three layouts, and switching among them with a single key becomes very awkward.

When using the standard facility, the [XKB keyboard module](../IvanPascal%20-%20XKB.md), you can load three keyboard layouts at once through its configuration files (in fact, up to four are possible). But then the switching key will no longer have just two states (Latin/Russian); instead, it will cycle through all three layouts.

In this situation, the small `xxkb` program can make life easier.

- Suppose you already have a suitable XKB configuration file with three keyboard layouts. If you do not, you can get one [here](../ru-koi-3gr) and place it in **`X11R6/lib/X11/xkb/symbols`** (you will either have to rename it to **`ru`** or adjust the corresponding XKB configuration files).

- If you use the file mentioned above, the "proper" layout (which should be used "by default") is assigned group number 3, while the "improper" one is group 2.

- Change the following line in the `xxkb` configuration file:

  ```text
  XXkb.group.alt: 3
  ```

  And, if you wish, change the assignments of the flag icons:

  ```text
  XXkb.mainwindow.xpm.2: su48.xpm
  XXkb.mainwindow.xpm.3: ru48.xpm
  XXkb.button.xpm.2: su48.xpm
  XXkb.button.xpm.3: ru48.xpm
  ```

- Now, if `xxkb` is running, each newly started application will, "by default", switch between two groups: "Latin" and "proper Russian". For applications that need the "old" layout, you can select the "old" Russian layout with the right mouse button (it will be represented by a "Soviet" flag). From then on, in that application, the same keyboard switch will toggle between "Latin" and "old Russian".
