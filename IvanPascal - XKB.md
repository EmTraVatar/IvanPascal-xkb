# Introduction <!-- omit in toc --> 

This document is a transcription in MD of pages written by Ivan Pascal http://pascal.tsu.ru/en/xkb/ - archived at : https://web.archive.org/web/20190724015820/http://pascal.tsu.ru/en/xkb/ (the archiving dates range from 2004 to 2019).

These pages are sometimes given as reference about XKB, but the original location is not available anymore. Therefore I decided to transcript them here. My strategy was to keep the original text as much as possible, I made only small typographic modification and spell checking.

Some of the original pages are written in Russian only, in that case, I used automatic translation by Copilot.

Any suggestions are welcome to improve transcription or translation.

If you have any comment about what Ivan Pascal wrote, maybe I can add a special paragraph for it.

[EmTra - Dec. 2026]

> [!note]
> Ivan Pascal wrote this text for FreeBSD operating system.

# Table of content <!-- omit in toc --> 

- [1. How to configure XKB](#1-how-to-configure-xkb)
  - [1.1. The XKB 'database'](#11-the-xkb-database)
  - [1.2. Three methods to describe XKB full configuration.](#12-three-methods-to-describe-xkb-full-configuration)
    - [1.2.1. The first method.](#121-the-first-method)
    - [1.2.2. The second method](#122-the-second-method)
    - [1.2.3. The third method](#123-the-third-method)
  - [1.3. Some suggestions](#13-some-suggestions)
- [2. One another way to describe XKB configuration](#2-one-another-way-to-describe-xkb-configuration)
  - [2.1. This file format](#21-this-file-format)
  - [2.2. XKB configuration components](#22-xkb-configuration-components)
  - [2.3. Initial value for `modifiers` set](#23-initial-value-for-modifiers-set)
  - [2.4. Initial value for control flags set](#24-initial-value-for-control-flags-set)
  - [2.5. Modifiers that must be ignored in GrabKey mode](#25-modifiers-that-must-be-ignored-in-grabkey-mode)
  - [2.6. List of 'internal modifiers'](#26-list-of-internal-modifiers)
  - [2.7. Group 'adjust method'](#27-group-adjust-method)
  - [2.8. Bell parameters](#28-bell-parameters)
  - [2.9. Some timeouts](#29-some-timeouts)
  - [2.10. Parameters of 'mouse cursor acceleration'.](#210-parameters-of-mouse-cursor-acceleration)
  - [2.11. Switch on/off AccessX 'sound indication' modes](#211-switch-onoff-accessx-sound-indication-modes)
- [3. Some words about XKB internals](#3-some-words-about-xkb-internals)
  - [3.1. The basic terms - codes and symbols](#31-the-basic-terms---codes-and-symbols)
  - [3.2. Two parts of XKB and compatibility problem](#32-two-parts-of-xkb-and-compatibility-problem)
  - [3.3. Symbols table](#33-symbols-table)
  - [3.4. Actions table](#34-actions-table)
  - [3.5. XKB state: current group number](#35-xkb-state-current-group-number)
  - [3.6. "Keeping in range" methods for group number](#36-keeping-in-range-methods-for-group-number)
  - [3.7. Modifiers](#37-modifiers)
  - [3.8. XKB state : modifiers](#38-xkb-state--modifiers)
  - [3.9. Shift level calculation - Key types](#39-shift-level-calculation---key-types)
  - [3.10. What other data each keycode description has](#310-what-other-data-each-keycode-description-has)
    - [3.10.1. Keep group number in range method](#3101-keep-group-number-in-range-method)
    - [3.10.2. Key behavior](#3102-key-behavior)
    - [3.10.3. Exceptions set](#3103-exceptions-set)
    - [3.10.4. Real and virtual modifiers](#3104-real-and-virtual-modifiers)
  - [3.11. XKB state : control flags (XKB Controls)](#311-xkb-state--control-flags-xkb-controls)
  - [3.12. Indicators](#312-indicators)
  - [3.13. Compatibility table](#313-compatibility-table)
- [4. Few other terms](#4-few-other-terms)
  - [4.1. Radio Groups](#41-radio-groups)
  - [4.2. Overlay group](#42-overlay-group)
  - [4.3. AccessX - Additional services for physically impaired persons](#43-accessx---additional-services-for-physically-impaired-persons)
  - [4.4. Mouse emulation](#44-mouse-emulation)
  - [4.5. Bell features extension](#45-bell-features-extension)
- [5. XKB configuration files](#5-xkb-configuration-files)
  - [5.1. Common notes about XKB configuration files language](#51-common-notes-about-xkb-configuration-files-language)
    - [5.1.1. Statements that are common for all file types](#511-statements-that-are-common-for-all-file-types)
      - [5.1.1.1. `include` statement](#5111-include-statement)
      - [5.1.1.2. Merge mode](#5112-merge-mode)
      - [5.1.1.3. More details about `include` statement](#5113-more-details-about-include-statement)
  - [5.2. Common structure of XKB configuration files](#52-common-structure-of-xkb-configuration-files)
    - [5.2.1. Simple configuration](#521-simple-configuration)
    - [5.2.2. Set of simple sections](#522-set-of-simple-sections)
    - [5.2.3. File types](#523-file-types)
    - [5.2.4. Flags](#524-flags)
    - [5.2.5. Set of complex sections](#525-set-of-complex-sections)
  - [5.3. File of type `xkb_keycodes`](#53-file-of-type-xkb_keycodes)
    - [5.3.1. Variable Declaration](#531-variable-declaration)
    - [5.3.2. Key Name Declaration](#532-key-name-declaration)
    - [5.3.3. Key Alias Declaration](#533-key-alias-declaration)
    - [5.3.4. Indicator Name Declaration](#534-indicator-name-declaration)
    - [5.3.5. Example of a file of type xkb\_keycodes](#535-example-of-a-file-of-type-xkb_keycodes)
  - [5.4. The `xkb_types` type file](#54-the-xkb_types-type-file)
    - [5.4.1. Virtual modifiers declaration](#541-virtual-modifiers-declaration)
    - [5.4.2. Key type description](#542-key-type-description)
      - [5.4.2.1. `modifiers`](#5421-modifiers)
      - [5.4.2.2. `map[...]`](#5422-map)
      - [5.4.2.3. `level_name[...]`](#5423-level_name)
      - [5.4.2.4. `preserve[...]`](#5424-preserve)
    - [5.4.3. Predefined types](#543-predefined-types)
  - [5.5. The `xkb_compat` type files](#55-the-xkb_compat-type-files)
    - [5.5.1. Virtual modifier declaration](#551-virtual-modifier-declaration)
    - [5.5.2. Interpretation description](#552-interpretation-description)
      - [5.5.2.1. `useModMapMods`](#5521-usemodmapmods)
      - [5.5.2.2. `repeat` and `locking`](#5522-repeat-and-locking)
      - [5.5.2.3. `virtualModifier`](#5523-virtualmodifier)
      - [5.5.2.4. `action`](#5524-action)
    - [5.5.3. Group number to modifier mapping](#553-group-number-to-modifier-mapping)
    - [5.5.4. Indicator behavior description](#554-indicator-behavior-description)
      - [5.5.4.1. modifiers, groups and controls](#5541-modifiers-groups-and-controls)
      - [5.5.4.2. `whichModState` and `whichGroupState`](#5542-whichmodstate-and-whichgroupstate)
      - [5.5.4.3. `allowExplicit`](#5543-allowexplicit)
      - [5.5.4.4. `drivesKeyboard`](#5544-driveskeyboard)
      - [5.5.4.5. `index`](#5545-index)
    - [5.5.5. Defaults declaration](#555-defaults-declaration)
  - [5.6. The `xkb_symbols` type file](#56-the-xkb_symbols-type-file)
    - [5.6.1. Declaration in xkb\_symbols type file](#561-declaration-in-xkb_symbols-type-file)
    - [5.6.2. Virtual modifier declaration](#562-virtual-modifier-declaration)
    - [5.6.3. Group name declaration](#563-group-name-declaration)
    - [5.6.4. Key description](#564-key-description)
      - [5.6.4.1. `type`](#5641-type)
      - [5.6.4.2. `locks`](#5642-locks)
      - [5.6.4.3. `repeat`](#5643-repeat)
      - [5.6.4.4. `groupswrap`, `groupsclamp`, \`groupsredirect](#5644-groupswrap-groupsclamp-groupsredirect)
      - [5.6.4.5. `radiogroup` and `allownone`](#5645-radiogroup-and-allownone)
      - [5.6.4.6. `overlay1` and `overlay2`](#5646-overlay1-and-overlay2)
      - [5.6.4.7. `permanent...`](#5647-permanent)
      - [5.6.4.8. `vmods`](#5648-vmods)
      - [5.6.4.9. symbols](#5649-symbols)
      - [5.6.4.10. `actions`](#56410-actions)
      - [5.6.4.11. `[...]` only.](#56411--only)
    - [5.6.5. 'Set of exceptions'](#565-set-of-exceptions)
    - [5.6.6. The real modifiers binding description](#566-the-real-modifiers-binding-description)
    - [5.6.7. Defaults declaration.](#567-defaults-declaration)
  - [5.7. Actions description](#57-actions-description)
    - [5.7.1. Actions description in common](#571-actions-description-in-common)
    - [5.7.2. Actions for the XKB state change](#572-actions-for-the-xkb-state-change)
      - [5.7.2.1. Modifiers change](#5721-modifiers-change)
      - [5.7.2.2. Group number change](#5722-group-number-change)
      - [5.7.2.3. Control flags (XKB Controls) change](#5723-control-flags-xkb-controls-change)
      - [5.7.2.4. ISO\_Lock action](#5724-iso_lock-action)
    - [5.7.3. Actions for mouse events emulation](#573-actions-for-mouse-events-emulation)
      - [5.7.3.1. Cursor movement](#5731-cursor-movement)
      - [5.7.3.2. Mouse buttons press](#5732-mouse-buttons-press)
      - [5.7.3.3. Mouse buttons press with locking](#5733-mouse-buttons-press-with-locking)
      - [5.7.3.4. A "default button" choice](#5734-a-default-button-choice)
    - [5.7.4. Other actions](#574-other-actions)
      - [5.7.4.1. Message sending](#5741-message-sending)
      - [5.7.4.2. Another key press emulation](#5742-another-key-press-emulation)
      - [5.7.4.3. X-server termination](#5743-x-server-termination)
      - [5.7.4.4. Screen switching](#5744-screen-switching)
      - [5.7.4.5. Pressing buttons of another device served by XKB](#5745-pressing-buttons-of-another-device-served-by-xkb)
    - [5.7.5. "Special" actions](#575-special-actions)
      - [5.7.5.1. "Empty action"](#5751-empty-action)
      - [5.7.5.2. "Raw" action](#5752-raw-action)
    - [5.7.6. Defaults declaration](#576-defaults-declaration)
- [6. Examples of modifying the XKB configuration](#6-examples-of-modifying-the-xkb-configuration)
  - [6.1. Where shall we experiment ?](#61-where-shall-we-experiment-)
  - [6.2. "First method"](#62-first-method)
  - [6.3. "Second method"](#63-second-method)
  - [6.4. "Third method"](#64-third-method)
  - [6.5. Example 1 - A new type for the Enter key](#65-example-1---a-new-type-for-the-enter-key)
  - [6.6. Example 2 - Adding a new "old" keyboard layout](#66-example-2---adding-a-new-old-keyboard-layout)
  - [6.7. Example 3 - "Variations on a theme" - "Russian/Latin" switches (and once again "Russian")](#67-example-3---variations-on-a-theme---russianlatin-switches-and-once-again-russian)
    - [6.7.1. First method - simple and inconvenient](#671-first-method---simple-and-inconvenient)
    - [6.7.2. Second method (using a modifier)](#672-second-method-using-a-modifier)
    - [6.7.3. Third method (using an additional group-number variable)](#673-third-method-using-an-additional-group-number-variable)
    - [6.7.4. "Final chord" - "detaching" from scan codes](#674-final-chord---detaching-from-scan-codes)
  - [6.8. Example 4 - A few more "switches"](#68-example-4---a-few-more-switches)
    - [6.8.1. First variant - "dedicated scan codes"](#681-first-variant---dedicated-scan-codes)
    - [6.8.2. Second variant - "overlays"](#682-second-variant---overlays)
- [7. Why doesn't Russification through XKB work ?](#7-why-doesnt-russification-through-xkb-work-)
  - [7.1. Who is to blame ?](#71-who-is-to-blame-)
    - [7.1.1. What are "Russian letters" ?](#711-what-are-russian-letters-)
    - [7.1.2. Xlib procedures for converting codes](#712-xlib-procedures-for-converting-codes)
    - [7.1.3. What does it mean - to "set the locale" ?](#713-what-does-it-mean---to-set-the-locale-)
    - [7.1.4. `X`'s `setlocale()`](#714-xs-setlocale)
    - [7.1.5. "Correct" and "incorrect" programs](#715-correct-and-incorrect-programs)
    - [7.1.6. Why do other methods of Russification work ?](#716-why-do-other-methods-of-russification-work-)
    - [7.1.7. Why are the "wrong letters" sometimes entered ?](#717-why-are-the-wrong-letters-sometimes-entered-)
  - [7.2. What to do ?](#72-what-to-do-)
    - [7.2.1. System configuration](#721-system-configuration)
  - [7.3. What to do with "incorrect" programs ?](#73-what-to-do-with-incorrect-programs-)
    - [7.3.1. Programs in "source code"](#731-programs-in-source-code)
    - [7.3.2. Multilingual programs](#732-multilingual-programs)
    - [7.3.3. Programs "in binaries"](#733-programs-in-binaries)
    - [7.3.4. Methods of "crude hacking"](#734-methods-of-crude-hacking)
      - [7.3.4.1. First method - the worst one](#7341-first-method---the-worst-one)
      - [7.3.4.2. Second method - much better](#7342-second-method---much-better)
      - [7.3.4.3. Third method - the most correct one](#7343-third-method---the-most-correct-one)
- [8. Programs related to XKB](#8-programs-related-to-xkb)
  - [8.1. `xkbcomp`](#81-xkbcomp)
  - [8.2. `setxkbmap`](#82-setxkbmap)
  - [8.3. `xmodmap`](#83-xmodmap)
  - [8.4. `xkbwatch`](#84-xkbwatch)
  - [8.5. `xkbvleds` and `mxkbledpanel`](#85-xkbvleds-and-mxkbledpanel)
  - [8.6. `xkbevd` and `xkbbell`](#86-xkbevd-and-xkbbell)
  - [8.7. `xkbprint`](#87-xkbprint)
  - [8.8. A program for editing layouts - xkeycaps](#88-a-program-for-editing-layouts---xkeycaps)
  - [8.9. Indicator-switchers](#89-indicator-switchers)
    - [8.9.1. `kkb`](#891-kkb)
    - [8.9.2. FvwmKb](#892-fvwmkb)
    - [8.9.3. fookb](#893-fookb)
    - [8.9.4. xxkb](#894-xxkb)

# 1. How to configure XKB

*Source : http://pascal.tsu.ru/en/xkb/setup.html*

## 1.1. The XKB 'database'

At the Xserver start its keyboard module XKB reads all needed data from text files that are the `database` of the XKB configuration.

Strictly speaking most of these files XKB doesn't read itself. It calls `xkbcomp` to translate these files to a binary form that XKB can understand.

But for users this is not important because `xkbcomp` is called automatically and this action is invisible for users.

The XKB configuration database consists of 5 components:

**keycodes**

> Tables that define symbolic names for key scan-codes \
> For example
> ```c
> <TLDE>= 49;
> <AE01> = 10;
> ```

**types**

> Describes key types. A key type defines, how the code produced by a key must be changed in dependence of `modifiers` (Control, Shift and so on). For example `letter` keys have type `ALPHABETIC`. This means that they will produce different codes depending on the states of the `[Shift]` and `[CapsLock]` keys. The `[Enter]` key has another type: `ONE_LEVEL`. That means that its code is always the same independent of any modifiers state.

**compat (abridged from compatibility)**

> Describes modifiers 'behavior'. XKB has some internal variables that finally define, symbol will be produced when a key is passed in every specific case. The `compat` files describe, how these internal variables must change when any modifier key passed. These files also describe the behavior of the LED-indicators on the keyboard.

**symbols**

> This is the main table in which for every scan-code (the symbolic names are defined in `keycodes`) all possible values (`symbols`) are specified. Of course the number of such values depends on the key type (that is described in `types`) and what value will result in a specific case depends on the modifiers state and their behavior (described in `compat`).

**geometry**

> Describes keyboard geometry - key placement on a physical keyboard. This description XKB doesn't use by itself but it can be useful for applications like xkbprint that draw keyboard images.

All these components correspond to subdirectories in directory `{XROOT}/lib/X11/xkb`. (I will write it as `{XKBROOT}`).

It must be mentioned that every such directory has several files (sometimes many) with different settings. Each file can contain several sections (parts, blocks) like

```c
component_type "section_name" {........};
```

So to specify a single setting one has to write something like

```c
file_name(section_name)
```

for example

```c
us(pc104)
```

At the same time usually one of sections in such file is marked with `flag` default. For example

```c
xkb_symbols "pc101" {...}; default xkb_symbols "pc101euro" {...}; xkb_symbols "pc102" {...}; xkb_symbols "pc102euro" {...};
```

This means that if one specifies only a file name, this section from the file will be used.

## 1.2. Three methods to describe XKB full configuration.

All components needed for XKB configuration can be described in the Keyboard section of the X server config file.

### 1.2.1. The first method.

The first way is to specify explicitly every component. For example

```c
XkbKeycodes "xfree86" XkbTypes "default" XkbCompat "default" XkbSymbols "us(pc104)" XkbGeometry "pc(pc104)"
```

or for XFree86 4.x version

```c
Option "XkbKeycodes" "xfree86" Option "XkbTypes" "default" Option "XkbCompat" "default" Option "XkbSymbols" "us(pc104)" Option "XkbGeometry" "pc(pc104)"
```

As you guess it means that

- `keycodes` description must be taken from file "xfree86" from `{XKBROOT}/keycodes` directory and namely section marked default from this file;
- `types` description must be taken from file "default" from `{XKBROOT}/types` directory;
- `compat` description must be taken from file "default" from `{XKBROOT}/compat` directory;
- `symbols` description must be taken from file "us" from `{XKBROOT}/symbols` directory, section "pc104";
- `geometry` description must be taken from file "pc" from `{XKBROOT}/geometry` directory, section "pc104";

It needs to be mentioned that any section in any component can contain an instruction`include "file_name(section_name)"` (of course section_name can be omitted).

That means (as you guess) that some other description must be inserted from specified file/section to current section.

So the full description can include data from many other files besides files you explicitly specify in the X server configuration file.

### 1.2.2. The second method

You can specify the full set of components by one name. Such components sets are named `keymaps` and like single components are placed in separate files (that can contain any number of sections) in `{XKBROOT}/keymap` directory.

Usually every `keymap` section contains `include` instructions only that define from which files XKB has to get every component. (In the most general case it can contain a full description of every component.) For example

```c
xkb_keymap "ru" { xkb_keycodes { include "xfree86" }; xkb_types { include "default" }; xkb_compatibility { include "default" }; xkb_symbols { include "en_US(pc105)+ru" }; xkb_geometry { include "pc(pc102)" }; };
```

Note that one include instruction can contain several files (sections) separated by "+" signs. Of course it means that all these sections must be inserted sequentially.

Thus you can specify one complete `keymap` instead of five separate components. For example :

```c
XkbKeymap "xfree86(ru)"
```

or for XFree86 4.x

```c
Option "XkbKeymap" "xfree86(ru)"
```

Unfortunately this method is very inflexible. Since XKB ignores all other options when an XkbKeymap option is found, you can't 'tune' a single component in the X server configuration file.

### 1.2.3. The third method

And here is the third method that differs from the two previous methods.

A configuration can be defined not only by a components list, but in terms of `Rules`, `Model`, `Layout`, `Variant` and `Options`. In this list only `Rules` is a file that contains a table of rules that tell how to select all five components in dependence of the values of `Model`, `Layout`, etc.

All other terms are 'keywords' only that are used to search component files (keycodes, types, compat, symbols and geometry) in the rules table. Of course this search will be performed by XKB itself at startup time.

In the other words `Rules` defines a function (in mathematical meaning) which arguments are `Model`, `Layout`, `Variant` and `Options`. And the return value is a vector of components - keycodes, types, compat, symbols and geometry (or a full keymap).

The Rules files also are placed in the `{XKBROOT}/rules` directory. If you look at such file, you can find lines that begin with a `!` sign. This is 'pattern' that describes, how to interpret the following lines (rules itself).

For example pattern

```c
! model = keycodes geometry
```

means that the following lines are rules and specify how to select keycodes and geometry files by 'Model' value. For example

```c
pc104 = xfree86 pc(pc104)
```

means that if `Model` value is "pc104" word so keycodes must be taken from `{XKBROOT}/keycodes/xfree86` file and geometry must be taken from `{XKBROOT}/geometry/pc` file "pc104" section.

And for example pattern

```c
! model layout = symbols
```

means that the following lines define, how to select symbols file and section in dependence of `Model` and `Layout` values.

You can see also, that some lines from rules file can contain wildcards - "*" sign. It means that you cannot only use words listed in rules file. If XKB can't find specified words exactly in left parts of rules it will anyway select appropriate component file name.

For example rule

```c
! model layout = symbols .... * * = en_US(pc102)+%l%(v)
```

means that if your `Model` and `Layout` was not found in previous lines XKB has to take pc102 section from en_US file as symbols and add to it a section which name is defined by `Variant` value from a file which name is defined by `Layout` value. (Thus in some case argument values can be file or section names. But in the common case they are 'keywords' only).

Also you can see that...

not all these terms are mandatory. Usually `Model` and `Layout` (and of course - `Rules`) are enough and Variant and/or Options are needed in some cases only.

And also :

- `Model` usually defines hardware (keyboard) type.
- `Layout` defines language (or rather alphabet) - which letters must be bound to keyboard keys.
- `Variant` means variant of letter placement on the keyboard of a language (Layout).
- `Options` usually defines behavior or placement of modifier keys Control and Group_switch (group_switch is switch for languages, for example English/Russian).

By the way note that although all Options consist of two words separated by a ":" sign, it doesn't mean that you can compose new options from two such parts of different options.

So if you decide to use the third method, you need to write in the X server configuration file XkbRules, XkbModel, XkbLayout words and if you need something non-standard, you have to write also XkbVariant and XkbOptions.

For example

```c
XkbRules "xfree86" XkbModel "pc104" XkbLayout "ru" XkbVariant "" XkbOptions "ctrl:ctrl_ac"
```

or for XFree86 4.x

```c
Option "XkbRules" "xfree86" Option "XkbModel" "pc104" Option "XkbLayout" "ru" Option "XkbVariant" "" Option "XkbOptions" "ctrl:ctrl_ac"
```

that means XKB has to

- in accordance with rules described in `{XKBROOT}/rules/xfree86` file choose settings for
- keyboard "pc104" type (104 buttons),
- Russian alphabet (English alphabet will be included by default),
- default variant (so this line can be omitted)
- and finally - additional options for your 'keyboard map' - "ctrl:ctrl_aa".

By the way, you can find descriptions - what meaning has what option and what Models and Layouts are defined in Rules (and what they mean) in xfree86.lst file (or another *.lst file if you use no xfree86 rules) that is placed in the same directory `{XKBROOT}/rules`.

## 1.3. Some suggestions

These suggestions were written for Russian users, so all examples assume that the needed language (alphabet) is Russian. Also note that the Cyrillic (Russian) alphabet is very different from Latin one, so in Russian 'symbols map' Latin and Cyrillic are placed in different XKB 'symbols group' and so russian users need a special 'group_switch' key to switch between these groups.

All examples are written for XFree 3.x version. If you use XFree 4.x I hope you understand how to change it.

The simplest way is to use special program for `X`'s configuration.

In XFree86 this program has the name XF86Setup. It uses the third method for XKB configuration with rules (XkbRules) - xfree86. All you need is to choose `Model` (XkbModel), `Layout` (XkbLayout) and `group_switcher` ("Russian/Latin" switcher).

Also if you need you can change 'Ctrl key place'. Of course in file it will look like XkbOptions lines.

So, let's run the XF86Setup program and choose the Keyboard section. In this screen you have to choose from menu Model (keyboard type) and Layout (language). Don't forget to choose needed 'group_switcher' and (if you want) - 'Ctrl place'.

When you exit the program, it will write appropriate lines to the Keyboard section of the XFree configuration file.

But if you want to write such lines manually, I can make some suggestions.

First of all note that 'key words' will be :
- xfree86 - X-Window 'architecture' name;
- pc101 (pc104, pc105 and so on) - keyboard type (number of buttons);
- ru - name of 'symbols map' with needed alphabet.

(If you have another architecture/hardware/alphabet you have to change these words accordingly.)

Let's begin with the second method - full keymap.

There are sets of full "keymaps" for xfree86 architecture (in XKB configuration files) that differ in language. They are all placed in xfree86 file and the section names reflect names of languages (or alphabets) - xfree86(us), xfree86(fr), xfree86(ru) and so on. The full list of keymaps you can find in the `{XKBROOT}/keymap.dir` file.

For 'russified' keyboard appropriate keymap is

```c
XkbKeymap "xfree86(ru)"
```

Unfortunately some time ago russian full keymap had a 'default group_switcher' inside symbols file, but from some XFree version this switcher was removed from symbols (it is right because an 'alphabetical' symbols map is not the appropriate place for such keys). But at the same time such switcher was not added in any place in any russian keymap. Therefore if you choose this method, you can't switch on Russian language anyway.

The only way to add this group_switcher is to edit `{XKBROOT}/keymap/xfree86` file. You can find this file in your system, then go to section "ru" in this file and add to line xkb_symbols appropriate switcher name. For CapsLock key it is group(caps_toggle). It means that this line must look like

```c
xkb_symbols { include "en_US(pc105)+ru+group(caps_toggle)"};
```

If you want to use the third method - by Rules, Model, Layout

As I told above

- rules name must match with architecture (xfree86);
- model name must match with keyboard type (pc101, pc102, etc.);
- layout name reflects language name (ru).

So an appropriate configuration looks like

```c
XkbRules "xfree86" XkbModel "pc104" XkbLayout "ru"
```

With help of XkbOptions you can choose the behavior of modifier keys. Possible values of XkbOptions and their descriptions you can see in the `{XKBROOT}/rules/xfree86.lst` file.

Don't forget that in recent versions of XFree there is no 'default group_switcher', so you have to specify it explicitly. For CapsLock key it will be

```c
XkbOptions "grp:caps_toggle"
```

And finally the first method - by separate XKB components (keycodes, compat, types, symbols, geometry).

If you don't know how to begin, you can look at any appropriate component set in a keymap file. Or try to figure it out from rules/model/layout. (For more details about such 'computation' see [Examples : Where shall we experiment ?"](#where-shall-we-experiment-))

I can suggest you :

- for keycodes use xfree86 value;
- for types and compat files default or complete will be suitable;
- geometry will be "pc" (of course only if your computer is IBM PC clone) and the number of buttons will define name of section in pc - pc(pc101), pc(pc102), pc(pc104). (The full list of possible geometries you can find in the `{XKBROOT}/geometry.dir` file).

The symbols require special attention. The symbols/ru file describes 'alphabetical' keys only. So if you want to write to the XkbSymbols line this file name only you will loose all other keys (including Enter, Shift/Ctrl/Alt, F1-F12, etc.).

Therefore symbols must consist of at least two files - en_US(pc101) (section name depends of number of keys) and ru itself.

The full list of possible symbols is in `{XKBROOT}/symbols.dir` file.

Also you have to add a description of an appropriate "Russian/Latin" switcher to symbols. Description of all predefined group_swithers is in `{XKBROOT}/symbols/group` file.

So for the first method the configuration can look like

```c
XkbKeycodes "xfree86" XkbTypes "complete" XkbCompat "complete" XkbSymbols "en_US(pc101)+ru+group(caps_toggle)" XkbGeometry "pc(pc101)"
```

If you additionally want to change the behavior of other control keys (that in third method was defined by XkbOptions), you can find appropriate addition in `{XKBROOT}/rules/xfree86.lst` file. Then you have to 'plus' it to the XkbSymbols line. For example

```c
XkbSymbols "en_US(pc101)+ru+group(shift_toggle)+ctrl(ctrl_ac)"
```

# 2. One another way to describe XKB configuration

*Source : http://pascal.tsu.ru/en/xkb/config.html*

There are one another way to describe XKB configuration. But in XFree it isn't used and isn't described. At the same time it allow :

- to set configuration for each display separately (if you have run some Xservers with different displays)
- to set initial values for XKB internal variables.

The additional configure file must be placed in `{XRoot}/lib/X11/xkb` directory and has name `X<digit>-config.keyboard`
where `<digit>` is display number (usually `X0-config.keyboard`)

## 2.1. This file format

First of all note all statements in this file looks like C language assignment statement

```c
XKB_option = expression ;
```

If statement is one per line then `;` sign at the end is unneeded. In any line (any place in line) comments can be inserted. Comments must begin from `#` or `//`.

`Expression` can be

- numeric value (for example - timeout value or group number)
- logical value - on or off
- string in quotes - "" (for example - file name)
- name of modifier, 'control flag' and so on.

If you need several modifiers (or flags) in one expression they have to be separated by `+` sign.

Also this file can use some variants of assignment statement. If statement defines initial value for control flags set (for example) that already have some flags by default the possible actions are :

- to remove specified files from flags set
  ```c
  flag_set -= flag1 + flag2 + ...
  ```

- to add specified files to flags set
  ```c
  flag_set += flag1 + flag2 + ...
  ```

- completely replace existent flags set by specified in the statement

  ```c
  flag_set = flag1 + flag2 + ...
  ```

In this file you can specify...

## 2.2. XKB configuration components

```c
rules = "..." model = "..." layout = "..." variant = "..." options = "..." keymap = "..." keycodes = "..." geometry = "..." types = "..." compat = "..." symbols = "..." (or symbolstouse = "...")
```

They describe the same options that in general Xserver configure file `XF86Config`.

Remind that 'additional configuration file' can be composed for each display separately. So it makes sense to use here components (or rules/model/layout/etc.) that for this display are differ from 'general' (from XF86Config). Of course all such options here have bigger priority and overrides corresponding options from Xserver configuration file.

## 2.3. Initial value for [`modifiers`](#modifiers) set

```c
modifiers [ = | -= | += ] modifier1 + modifier2 + ...
```

Where `modifier*` is name of one of "real modifiers" - `shift`, `lock`, `control` (or `ctrl`), `mod1`, `mod2`, `mod3`, `mod4`, `mod5`.

As I told above in this statement "variants of assignment" can be used - `-=` - remove modifier(s), `+=` - add modifier(s), `=` - replace modifier set by specified one in statement.

(It need to be mentioned that by default at server start this modifiers set is empty. So operation '+=' or '=' only makes sense. And their actions in this case have no differences.)

## 2.4. Initial value for [control flags](#xkb-state-control-flags-xkb-controls) set

```c
controls [ = | -= | += ] flag1 + flag2 + ...
```

As in previous statement operation can be remove/add/replace ('-='/'+='/'=').

`Flags` can be :

- **`repeat` (or `repeatkeys`)**

    > allow key autorepeat \
(it is allowed by default so only their removing makes sense - controls `-= repeat`);

- **`mousekeys`**

    > switch on `mouse emulation`;

- **`mousekeysaccel`**

    > switch on `accelerated mode` for mouse cursor movement

- **`overlay1`**
- **`overlay2`**

    > switch on corresponding [`overlays`](#overlay-group)

- **`ignoregrouplock`**

    > to ignore `current group` in GrabKey mode

- **`audiblebell`**

    > switch on (off) keyboard bell. Remind that XKB can send [`bell-events`](#bell-features-extension) to 'juke-box' (that will play sounds or music) instead of ordinary 'cheep'. If you system have such 'juke-box' you can switch of keyboard bell.

- **`accessxkeys`**

- **`slowkeys`**

- **`bouncekeys`**

- **`stickykeys`**

- **`accessxtimeout`**

- **`accessxfeedback`**

    > switch on several modes of AccessX (for Physically Impaired Persons).

## 2.5. Modifiers that must be ignored in GrabKey mode

```c
ignorelockmods [ -= | += | = ] modifier1 + modifier2 + ... (or ignorelockmodifiers ...)
```

## 2.6. List of 'internal modifiers'

```c
internalmods [ -= | += | = ] modifier1 + modifier2 + ... (or internalmodifiers ...)
```

This is modifiers set that must be used inside Xserver (for 'action' selection if exists) and must not be reported to client applications in keyboard events

## 2.7. Group ['adjust method'](#keeping-in-range-methods-for-group-number)

```c
groups = [ wrap | clamp | number ] (or outofrangegroups ...)
```

It defines 'group adjustment method'. Remind that such method can be wrap, clamp or redirect. In the last case additional data required - group number 'what number redirect to' if original group number is out of bounds.

So redirect method can be specified in form

```c
groups = group_number
```

## 2.8. Bell parameters

```c
bell = number (or bellvolume = number ) bellpitch = number bellduration = number click = number (or clickvolume = number )
```

All this statements define 'cheeper' parameters (bell) and 'keyboard click' (ordinary click is sound shorter than bell).

Statements bell and click also can looks like

```c
bell = [ on | off ] click = [ on | off ]
```

that means (as easy to guess) that these signals must be switched on/off. If command is "to switch on signal" without any volume the volume assumed 100.

## 2.9. Some timeouts

- **`repeatdelay = number`**

    > delay (in milliseconds) between key press and autorepeat begin;

- **`repeatinterval = number`**

    > interval (in milliseconds) between autorepeats;

- **`slowkeysdelay = number`**

    >in slowkeys mode key considered as pressed when it is in pressed (physically) state some time interval to avoid 'accidental bump' of key. This parameter define such time interval.

- **`debouncedelay = number`**

    > in bouncekeys mode XKB temporary desible key after key press or release to avoid 'key bounce' when it pressed inaccurately. This parameter define time interval when key be disabled.

- **`accessxtimeout = number` (or `axtimeout = number`)**

    > delay (in seconds) after what AccessX mode will be switched off automatically. This parameter have sense if corresponding 'control flag' is up - (`controls += ... accessxtimeout ...`)

## 2.10. Parameters of 'mouse cursor acceleration'.

- **`mousekeysdelay = number`**

    > delay (in milliseconds) between 'mouse key' press and its autorepeat begin (the same as repeatdelay for other keys);

- **`mousekeysinterval = number`**

    > autorepeat interval (the same as repeatinterval for other keys);

- **`mousekeysmaxspeed = number`**

    > maximum speed of cursor movement in pixels per event (precisely - if XKB 'action' of mouse movement key MovePtr have argument 'move per event' more than one than maximum speed will be product <move per event>x<mousekeysmaxspeed>);

- **`mousekeystimetomax = number`**

    > how many repeats have to occur before speed reach max value;

- **`mousekeyscurve = number` (in bounds -1000:1000)**

    > acceleration 'curve Factor' ( in accelerated mode cursor speed grows from initial value to maximun not linear but as X^(1 + curve/1000). \
    > If `mousekeyscurve = 0` than growth is linear)

## 2.11. Switch on/off AccessX 'sound indication' modes

```c
accessxtimeoutctrlson [ -= | += | = ] option1 + option2 + ... (or axtctrlson ...) 
accessxtimeoutctrlsoff [ -= | += | = ] option1 + option2 + ... (or axtctrlsoff ...)
```

here 'options' can be - slowkeyspress, slowkeysaccept, feature, slowwarn, indicator, stickykeys, slowkeysrelease, slowkeysreject, bouncekeysreject, dumbbell.

For more details about these modes see documentation (XKBlib) from XFree86 distributive.

# 3. Some words about XKB internals

*Source : http://pascal.tsu.ru/en/xkb/internals.html*

- [The basic terms - codes and symbols.](#the-basic-terms---codes-and-symbols)
- [Two parts of XKB and compatibility problem.](#two-parts-of-xkb-and-compatibility-problem)
- [Symbols table.](#symbols-table)
- [Actions table.](#actions-table)
- [XKB state: current group number.](#xkb-state-current-group-number)
- ["Keeping in range" methods for group number.](#keeping-in-range-methods-for-group-number)
- [Modifiers.](#modifiers)
- [XKB state: current modifiers set.](#xkb-state-modifiers)
- [Shift level calculation. Key types.](#shift-level-calculation-key-types)
- [What other data each keycode description has.](#what-other-data-each-keycode-description-has)
    - [Keep group number in range method.](#keep-group-number-in-range-method)
    - [Key behavior.](#key-behavior)
    - [Exceptions set.](#exceptions-set)
    - [Real and virtual modifiers.](#real-and-virtual-modifiers)
- [XKB state: control flags (XKB Controls).](#xkb-state-control-flags-xkb-controls)
- [Indicators.](#indicators)
- [Compatibility table.](#compatibility-table)
- [Radio Groups](#radio-groups)
- [Overlays.](#overlay-group)
- [AccessX. Additional services for physically impaired persons.](#accessx-additional-services-for-physically-impaired-persons)
- [Mouse events emulation.](#mouse-emulation)
- [Bell features extension.](#bell-features-extension)

## 3.1. The basic terms - codes and symbols

The main XKB module function is convertion of the pressed keys scan-codes to the symbol codes.

In the XKB documentation scan-codes are named `keycodes` and the symbols codes are named simply `symbols`.

Of course the "symbols" term doesn't mean printable symbol codes only (letters, digits, punctuation, etc.). This term includes "control symbols" (such as Esc, Enter, Backspace, etc.) and codes that can influence to state of XKB itself and so to other symbols choice procedure (alphabet switcher, Control, Shift, Alt, etc.).

## 3.2. Two parts of XKB and compatibility problem

First of all I should tell some words how scan-codes to symbols conversion occurs in the X Window System without XKB module.

The X-server itself doesn't converts keycode to symbol. When you press or release any key X-server keyboard module sends "message about event" (or simply event) to application.

Such message contains scan-code and "keyboard state" only. The keyboard state is bit flags set that reflects the state of "modifer keys" - `Shift`, `Control`, `Alt`, `CapsLock`, etc.

So namely application has to decide what symbol match to this scan-code when such modifiers are set.

Of course for this purpose application can use "keyboard map table" stored in the X-server that contain lists of all possible symbols for each scan-code. Usually application gets this table from the X-server at start time.

Of course nobody writes such scan-code interpretation procedure for each application. There are special subroutines for this purpose in Xlib library.

Remind that the Xlib is set of low-level procedures for communication between application and the X-server. And even application use only hight-level library or toolkit (such as Xaw, Motif, Qt, gtk, etc.) this library in its own turn use Xlib as base.

So Xlib procedures knowing scan-code and modifiers state from event message choose appropriate symbol from keyboard map table derived from server at startup.

And the XKB module too sends to application scan-code and own state only. But unlike old module XKB have more complicated symbols table, different modifiers set and some other components of keyboard state.

Therefore for right working Xlib must contain procedures that are "XKB aware". Of course `X`'s that have server with XKB module also has XKB-aware Xlib.

So we can say that the XKB consists of two parts - module built in server and Xlib subroutines set that are part of each application.

But nobody forbids to use applications that was linked with old Xlib that doesn't know about XKB. It leads to "compatibility problem". XKB must be able to communicate with own Xlib and with old "non XKB-aware" Xlib too.

Of course such communication is not limited with messages about key press or release. Xlib procedures can send to X-server some requests (for example get symbols map) and commands (for example change some symbol placement in this table).

And even working with old Xlib XKB must react to such requests and commands to allow application work as correctly as possible.

## 3.3. Symbols table

What is simbols table that binds symbols with keycodes and modifiers state? Lets look for begining to "traditional" symbols table being used before XKB.

Like in many another keyboard modules it can be represented as simple two-dimensional table where each row corresponds to keycode and each column corresponds to modifier or modifiers combination.

First of all note that in the key press/release event only one byte (octet) allocated for modifiers. So there can be eight modifiers only. First three ones are named `Shift`, `Lock`, `Control` and all other are "unnamed" - `Mod1`, `Mod2`, `Mod3`, `Mod4`, `Mod5`.

I should note that though names of first three modifiers obviously hints what keys they should correspond actually they can be bind (it means modifiers will change own state at corresponded key press/release) to any other keys

But it's more important that the eight modifiers can form up to 256 different combinations. So in theory symbols table can include up to 256 columns. In the same time old standard strongly defines only first four columns. You can guess that only two modifiers are used to distinguish these columns, they are `Shift` and `Mode_switch`. (You can see that there isn't modifier with name `Mode_switch`. Yes, it's right. One of unnamed modifiers plays this role. And `Mode_switch` is name of one of control symbols. When application requests symbol table from server it also asks what modifier is bound to this control symbol.)

So first four columns corresponds to states:

| none modifiers | Shift | Mode_switch | Mode_switch+Shift |
| :---:          | :---: | :---:       | :---:             | 

In core protocol terms we can say that the `Mode_switch` choose one of two column groups (note that here "group" means not the same that the "XKB group" about which we will talk below). And `Shift` state choose one of two columns inside group.

Of course you know that the different group usually used for different alphabets and `Shift` choose small or capital letters inside one alphabet.

|  | <- Group 1 | ---> | <- Group 2 | -----------------> |
| :---: | :---: | :---: | ---: | :---: |
|  |  | Shift | Mode_switch | Mode_switch+Shift |
| ... | | | | |
| keycode 38 | a | A | Cyrillic_ef | Cyrillic_EF |
| keycode 39 | s | S | Cyrillic_yeru | Cyrillic_YERU |
| keycode 40 | d | D | Cyrillic_ve | Cyrillic_VE |
| ... | | | | |

Also note that neither `Lock` nor `Control` don't participate in symbol choice. If these modifiers are active so special Xlib subroutines makes additional conversion for symbol after its choice.

Lets return to XKB module. You can see that the main disadvantage of traditional symbols table is its unflexibility. Though there can be up to 256 columns but only first four can be standard processed and their dependence on modifiers hardcoded in Xlib.

Therefore one of the basic improvements brought by XKB is large flexibility in the table construction.

- First of all in XKB columns aren't strongly bound to concrete modifiers. One of XKB configuration file describes column number dependence on any modifiers set. Of course you can add or change such dependence by editing of this file. (More detail about it see below: [Shift level calculation. Key types.](#shift-level-calculation-key-types))
- The second one: in the same keyboard map different keys can contain different number of symbols and their dependence on modifiers. For example
    - `Enter` key doesn't depend on any modifiers state so in table its row has only one column.
    - key with symbols `1` and `!` has in table two columns and column choice depends on only `Shift` state.
    - but key with symbols `-`, `_` and `=` can have three columns and their choice depends on two modifiers - `Shift` and `Mod1`
- With such approach term "group" significantly change meaning. We can't define group as "pack of columns" because such pack size will be different for different keys.

    Generally with such flexibility of columns_to_modifiers binding we can forget about groups or simply speak that the "group" is group of columns united by one modifier state (`Mode_switch` for example) but ...

It is very useful to divide table into groups. First of all it makes easier to separate different alphabets in one keyboard map. Note that someone use two and more alphabets simultaneously. And strong bounds between alphabets allow to complete such parts independently.

And the second one is than more modifiers we involve to column choice then more complicated and difficult to understand keyboard map become.

So XKB design use radical approach - one keyboard map can contain some (up to four) tables. And these different table in XKB has name "XKB groups" (or simply groups).

It is more correctly to tell not "some two-dimensional tables in one map" but "each keycode can have up to four one-dimensional tables - groups".

Because...

- Some keys meaning (Enter for example) is the same for all alphabets. So they need not table division to separate groups.
- Even inside one group (alphabet) different keys can have different number of columns. It means that the table width varies not only "from group to group" but also "from keycode to keycode". So it is more convenient to describe each separate group for each separate keycode.
- And finally each keycode also has some other data (see [below](#key-behavior)) that doesn't depends on group number. So if we would have some "global" tables and would describe such data for the same key in different tables then this information could be inconsistent.

So...

- XKB keyboard map has keeps some one-dimensional tables of symbols for each `keycode`. Such table name is `group`.
- Each `group` table can contain some columns - `shift levels`.
- What one-line table is current is pointed by "current group number" (or simply `group`). X-server keeps current group number and reports it with keycode and current modifiers set in `key event`.
- Column (`shift level`) inside group is chosen by current modifiers set.
- Different `keycode` keycode can have different number of `groups`.
- Different group of the same `keycode` can have different number of `shift levels`.

| keycode | groups number | levels number | | | | |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| 36 | 1 | one column | Enter | | | |
| 38 | 1 | two columns | a | A | | |
| ^ | 2 | three columns | Cyrillic_ef | Cyrillic_EF | | |
| ^ | 3 | two columns | Greek_alpha | Greek_ALPHA | | |
| 21 | 1 | two columns | + | = | | |
| ^ | 2 | four columns | + | = | \ | ; |
| ... | | | | | | |

And finally I should say that the number of groups can be from 1 to 4 and number of levels can be up to 64.

## 3.4. Actions table

Besides "symbols table" keycode can have bound "actions table". This table also can be devided to `group` sub-tables and `levels`.

Unlike symbols table that is used by application (X-server only keeps it) actions table is used by server itself.

This table cells contains pointers to XKB internal procedures that changes "XKB state" - current [group](#xkb-state-current-group-number), current [modifiers set](#xkb-state-modifiers) and [internal control flags set](#xkb-state-control-flags-xkb-controls).

But it's more correctly to say that the `actions` functions isn't limited by XKB state changing. They also are used for:

- [mouse events emulation](#mouse-emulation) (pointer movement and mouse buttons press)
- special events generation
- screen switching
- X-server termination
- etc.

More detail about all possible `actions` can be read in [Actions description](#actions-description).

It is important that if some cell (defined by group and shift level)in action table is filled with action so corresponded cell in symbols table must exist and be filled with symbol (usually it's "control symbol").

Note that the old keyboard module has not actions mechanism.

## 3.5. XKB state: current group number

XKB keeps current group number in "internal state" table.

Strictly speaking, there are three internal variables for group number

- `locked group` - analogue `CapsLock` key action for groups
- `latched group` - analogue `Shift` key action for groups
- `base group` - one another shift value for group number

These variables values can be changed by `actions` bound to appropriate keys (`keycodes`).

And there is term `effective group` that is sum of all three mentioned variables. This value XKB server part calculates at every key press or release and reports to application in `key event` to allow aplication choose needed symbol. (Of course the same value server uses for `action` choice.)

## 3.6. "Keeping in range" methods for group number

Of course this sum can be bigger than number of groups are really used in keyboard map. To make from it some reasonable value XKB can use one of three methods:

- `Wrap` - XKB divides sum to number of defined groups and takes rest. It's method by default.
- `Clamp` - if sum is bigger than highest group it will be replaced with "last group number", if sum less than one the first group will be used.
- `Redirect` - if this method is used it need in XKB state one another value defined - number "where redirect to" (or "what replace with"). If sum is out of bounds this additional value will be used. By the way if this value also is out of bounds XKB will use first group.

## 3.7. Modifiers

Besides group number variables "XKB state" contains variables for bit flags that are named modifiers. These flags changes own state when keys like `Shift`, `CapsLock`, `Alt`, `Control`, etc. are pressed or released.

As I said above old protocol also has modifiers set. Their names are `Shift`, `Lock`, `Control`, `Mod1`-`Mod5`. In dependence on their state Xlib choose symbol from symbols table and can perform some additional actions such as make control symbols from ordinary symbols, change small letters to capital ones and so on.

Also application can interpret modifiers in own way and so change own behavior.

XKB has more modifiers and their behavior dependence on modifiers can be flexibly changed (not at start only but at work time too). But because of compatibility problem XKB needs to emulate traditional modifiers set for old client program (linked with old Xlib).

So traditional modifiers set in XKB have name `real modifiers` and names of each modifier are the same as in old standard.

And XKB also has 16 own internal modifiers that was named `virtual modifiers`.

Unfortunately one part of compatibility problem is that the `key event` allocates only eight bits for modifiers. So there is not way to report all sixteen XKB internal modifiers to the application in `key event` message. And XKB needs to map own `virtual modifiers` to `real modifiers` even when it communicates with XKB-aware application. The only consolation is you can map to one `real modifiers` as many `virtual modifiers` as you want.

Modifiers has some function:

- their state is used for `shift level` calculation for symbol and/or `action` choice;
- their state is used for indicators state calculation;
- and since they are used for `action` choice so they influence to all that the `actions` do - group number calculation, other modifiers state changing and so on.

## 3.8. XKB state : modifiers

Like group number modifiers set inside XKB distributed to three variables

- `locked modifiers`
- `latched modifiers`
- `base modifiers`

These variables values can be changed by `actions`.

And as for group there is term `effective modifiers` that is boolean sum (bitwise OR) of three mentioned variables. Of course since it is boolean addition XKB needn't any additional acts to keep sum in range.

## 3.9. Shift level calculation - Key types

XKB doesn't keep `shift level` like group number inside but calculates it from modifiers state every time when need it. And for each key level from modifiers dependence can be different.

To allow such flexibility XKB uses "key type".

Key type is some function (in mathematic meaning) that describes what modifiers need to be used for shift level calculation and what level match to certain modifiers combination.

And so each `group` sub-table for each `keycode` contains key type identifier.

When key is pressed XKB takes key type description from sub-table and useing this description and modifiers state as argument calculates cell number (what `shift level` means) symbol have to be chosen from.

I should note that though key type for each keycode sub-table can be changed flexibly XKB has "basic set" of key types and each keycode has any type as default. Therefore usually one needn't specify key types in keyboard map.

## 3.10. What other data each keycode description has

Besides symbols and actions tables each keycode description has some other variables:

- method for keeping group in range specific for this key;
- key behavior;
- exceptions set;
- real (modmap) and virtual (vmodmap) modifiers

### 3.10.1. Keep group number in range method

Since different keys can have different number of groups it can occur that the `effective group` value legal for whole keyboard map is too big for some particular keys.

In such case effective group must be corrected especially for current key.

Possible methods are the same as ["global" ones](#keeping-in-range-methods-for-group-number). By default `Wrap` method is used.

### 3.10.2. Key behavior

This variable consists of two parts - boolean flags and additional argument. In most cases additional argument is not needed but some flags assume additional numeric value. Of course argument meaning depends on flag meaning.

These flags defines:

- need this key "autorepeat" or not. (To say correctly this flag is stored in another place but it make no sense for our consideration.)
- must this key be "lockable" (it means that after first press/release this key stay logically pressed and will be unpressed after next press/release.) Such locking can be performed by hardware or emulated by XKB module.
- is this key the member of any [radio group](#radio-groups). For this flag additional argument means radio group identifier.
- is this key the member of any [overlay group](#overlay-group) There can be only two such group. What group is active in current time can be managed by one of two [XKB control flags](#xkb-state-control-flags-xkb-controls) (names of flags are `Overlay1` and `Overlay2`). So there are two flags in `key behavior` - "is it the member of the first overlay group" and "is it the member of the second overlay group". The additional argument means keycode which will replace this key keycode if the corresponded overlay group is active.

### 3.10.3. Exceptions set

It is bit mask that defines what keycode related data is "specified explicitly" and must not be changed in some cases. The thing is that the X-protocol include commands that allow application change symbol_to_keycode binding in keyboard map inside X-server. Of course these commands changes symbols placement only but doesn't change other data such as action, key behavior or key bound modifiers.

To allow XKB to move this data at symbol moving there is special mechanism - symbol [interpretation](#compatibility-table). Using this mechanism XKB can move non-symbol data bound to keycode when application requests the symbol moving.

But in some cases such changes can be considered as unwanted. So `exceptions set` can protect keycode related data against such implicit changes.

If application uses special XKB-protocol requests this protection is unneeded.

This mask can forbid

- to change key type (number of shift levels) for each group sub-table;
- changes that can occur at interpretation processing; you can forbid:
    - all changes;
    - `autorepeat` or `lock` flags changes;
    - keycode bound modifiers changes;

### 3.10.4. Real and virtual modifiers

First of all note that there are two variables for each keycode (`modmap` and `vmodmap`) one variable for real modifier and another one for virtual modifiers.

The real modifier is used for traditional modifiers set emulation but virtual modifier can be used as argument for actions bound to this key.

I should say that the virtual modifiers set (`base`, `locked` and `latched`) can be changed by appropriate `action`. Of course this action must has argument that describes what modifiers will be switched on/off. And if you describe such action you can specify modifiers names explicitly or refer to `vmodmap` (that means "set/unset modifiers bound to this key").

But modifiers in the "emulated traditional modifiers set" changes automatically at key press/release. You can guess that the "emulated modifier" for particular key is modifier kept in the real modifier variable (`modmap`) of this key.

Also these two variable are used for the virtual_to_real modifier mapping. Remember that the virtual modifier has not any effect while it is not mapped to any real modifier.

## 3.11. XKB state : control flags (XKB Controls)

Besides group number and modifiers set there is another one set of bit flags in XKB state. But in difference to group and modifiers that are distributed to three variables (`base`, `locked`, `latched`) this set occupies only one variable.

Control flags set contain flags that are used for switching XKB modes and isn't reported to application.

These flags are used for

- switching [overlay mode](#overlay-group) for keyboard parts;
- switching [mouse events emulation](#mouse-emulation) modes.
- switching [AccessX](#accessx-additional-services-for-physically-impaired-persons) subsystem modes.
- and some other XKB properties.

XKB controls (like group number and modifiers) can be changed by appropriate [`action`](#actions-table) bound to some keys.

## 3.12. Indicators

You know that besides key keyboard has some indicator LEDs. These indicators management is XKB duty too.

XKB can have up to 32 indicators.

Of course keyboard has only 3-4 LEDs and so can show state of first 3-4 XKB indicators. These indicators have name "physical indicators" and all other are "virtual indicators". Virtual indicators state can be read from XKB and be showed by special programs (`xkbvleds`, `mxkbledpanel`).

Each indicator can be bound to some component of "XKB state" (modifier, group number or XKB control flag) and so indicator state will reflect state of own XKB state component.

And there are special XKB protocol requests that can be used by application to change some indicator state (to switch on/off). Note that I talk about possibility to switching on/off LED only but not about changing keyboard state component bound to this lamp.

Therefore each indicator description has some flags that defines:

- could application change this indicator state (or to switch it on/off you need to change keyboard state);
- is this indicator bound to some keyboard state component or it is used by applications only;
- and finally, has this indicator "feedback". It means you can make indicator has influence to bound component and request to change indicator state will cause change of component state (modifier state or group number or control flag state).

## 3.13. Compatibility table

As I already mentioned above, XKB needs to solve the "compatibility problem" working with application that aren't XKB-aware and that use traditional protocol requests.

Of course XKB can process such requests but the problem is that the XKB has some new terms and mechanisms absent in traditional protocol (core protocol). You guess that the core protocol requests doesn't deal with these mechanisms.

- First of all XKB has more modifiers (and can change their behavior flexibly). Therefore XKB needs to support eight traditional modifiers and to map own modifiers to these ones (as I told above).
- The second one is that the group number in the core protocol has another meaning. I already said that there are only two groups that can be switched by the `Mode_Switch` key and the current group in keyboard state can be reflected by one of unnamed (`Mod1`-`Mod5`) modifiers that is bound to `Mode_Switch`.

  Thus in core protocol the current group (base/alternative group) indication needs only one bit and this bit is one of modifiers. But XKB for current group number delivering heeds two-bit field and in keyboard event this field placed separately from the modifiers set.

  Also in old keyboard protocol standard each group consists of two levels exactly though each keycode can have up to 256 symbols. First four cells in keycode row are "two groups of two levels". All other cells application can choose in dependence on Mod1-Mod5 modifiers state in own way.

  Therefore for compatibility XKB needs...

  - First of all convert own "group sub-table" to one row of traditional symbols table (to say honestly I still don't understand this action rules except simplest case such as "two group of two levels").
  - And the second one, to convert own group number to any real modifier state.

- The last problem is that the old keyboard module hasn't `actions` that are main feature provide XKB behavior flexibility. It leads to problem when non XKB-aware program will request change of some symbol_to_keycode binding. Since such program even doesn't suspect that this keycode can have also some action bound, it's possible that the application will move "alphabet switcher" to another key but action that really do such switching will stay on old place.

  To solve this problem XKB has table of "control symbols interpretation" (or simply interpretation table). This table connects symbols codes and corresponded actions. Of course only control symbols (such as `Caps_Lock`, `Shift`, `Num_Lock`, `alphabet switcher`, etc.) presents in this table.

  Besides symbols and actions itself each `interpretation` keeps some additional data that is "real modifier list" and "match criterion" (such as "any of modifiers", "all of modifiers", "specified modifiers only", etc.).

  Every time at symbols binding change XKB searches this symbol in interpretation table (note that the XKB also do it at X-server start time). If symbol is found XKB with symbol binding also perform corresponded action binding to the same position in keycode table. The additional data (modifier and match criterion) also can be used for seeking appropriate place for action.

  Also interpretation can change some other keycode properties such as autorepeat and locking flags and virtual modifier (bound to keycode).

  I should remind that the keycode can have "exceptions set" that protects keycode properties against such changes.

  I should mention that though `actions` can be specified in keyboard map tables but to place all `actions` in `interpretation` table is "right thing". Since in this table each action is bound to control symbol (not to some position in keycode tables) and XKB moves action from interpretation table to keyboard map at configuration load time so it allow XKB to find most appropriate place for each action. Thus all symbols and actions will be bound to keycode in most correct way.

# 4. Few other terms

## 4.1. Radio Groups

XKB module allow to unite some keys to one radio-group. It means that all keys states in such group depends on each other. At one key press all other keys become unpressed.

Of course pressed key will stay in pressed state until some other key of group will be pressed. The belonging of concrete key to radio-group can be defined in "key behavior".

In the same place you can specify one additional property for radio-group that defines possibility to release all keys simultaneously. Usual radio-group definition assumes that the one of keys always must be in pressed state. To release it you need to press any another key but in such case this second key become pressed. If radio-group has property "allow to release all keys" you can simply press logically pressed key one more time and this key (and all other from group) will become logically unpressed.

XKB allow to have up to 127 radio groups.

## 4.2. Overlay group

XKB allow some keys to have alternative scan-code (keycode). It means that in normal state when such key is pressed and keyboard generates its scan-code XKB use this scan-code in usual way. But when overlay mode is switched on XKB replaces this scan-code by alternative one ant then deal with this new code.

Such group of keys that has alternative keycodes is named "overlay group" (or simply overlay). There can be only two such group. The belonging of concrete key to overlay group and alternative keycode itself can be defined in "key behavior".

## 4.3. AccessX - Additional services for physically impaired persons

There are people who has limited mobility of hands (fingers) or need to use some devices to access keyboard.

The problems can occur are:

- It's impossible to press two (or more) keys at the same time (for example `Shift`+"letter"). To solve this problem XKB has `StickyKeys` mode. This mode change behavior of modifier keys and allow to press they in sequence instead of simultaneously. For example instead of `Shift+Control+C` one can press and release `Shift` key then press and release `Control` key and then press `C` key. Note that only modifier keys become "sticky". It means that after modifier key press the XKB waits another key press but when ordinary (letter) key press the XKB gnerates keyboard event.

  On the other hand this mode itself can cause problem if modifier key was pressed by a mistake. Therefore `StickyKeys` mode has special delay time when the XKB waits another key. After this time expire key become logicaly unpressed.

- Some user can accidentally "bounce" key when he press or release it. To avoid such "bounce effect" the XKB has `BounceKeys` mode. This mode means that after first physical key press this key become "insensible" and so will ignore other press/release at some time.
- Some user can accidentally bump unneeded key while moving hand from key to key. To solve this problem the XKB has `SlowKeys` mode. In this mode each key is considered as pressed if it is physically pressed while some time. In the other words if you will press key and then release it quickly the XKB will ignore such short term press.
- It can be hard or impossible to move mouse device. To solve this problem the XKB can emulate mouse events by keyboard. for more details about this mode, see [below](#mouse-emulation).

All these modes are performed by part of XKB module that has name AccessX. Each mode can be switched on/off by change of XKB control flags with the same names.

Also note the AccessX modes switching on itself can be a problem. (Lets imagine that user needs `StickyKeys` mode but to switch it on he need to press complex key combination). Therefore to switch on some modes the special actions are used:

- If `Shift` key is physically pressed and stay in such state more then 8 seconds the `SlowKeys` mode become active.
- If `Shift` key is pressed sequentially five times the `StickyKeys` mode become active.

But to make the XKB recognize such "magic sequences" a special mode (`AccessXKeys`) must be switched on in its own turn. To activate it you can ...

- to specify special command line option at X-server start or
- to set needed control flag in XKB configuration file or
- to set the same flag by pressing key with appropriate `action`. (by default such key absent but you can add it in keyboard map if you need).

On the other hand if one of AccessX modes is active but computer is used by different users this mode can disturb some people. Therefore the XKB has special option that allow automatically switch off AccessX modes if keyboard stay not in use long time. And `StickyKeys` mode (simultaneous key pressing emulation by sequential press) become inactive if you will press some keys really simultaneously.

This automatic deactivation (as the other modes) can be switched on/off by corresponded XKB control flag (`AccessXTimeout`).

And finally, AccessX has special mode of additional sound indication of all events such as several timeouts begin and end and LEDs switching. To allow users distinguish these events (especially when more then one AccessX mode is active) the XKB tries to make different sounds (in pitch and duration) for different events as far as hardware allow.

This mode as the other modes can be switched on/off by corresponded XKB control flag (`AccessXFeedback`). Also sound for separate events can be switched on/off separately.

## 4.4. Mouse emulation

The XKB can emulate mouse events by keyboard. It means that it can be configured to produce events about mouse movement and mouse button pressing instead of key press events.

It can be done by corresponded [actions](#actions-table) such as "pointer movement", "mouse button press", "mouse mouse button choice".

Some details:

- In pointer movement `action` you can specify both coordinates or their changes. Coordinates can be absolute (it means that you specify a point on screen exactly) or relative that means movement to some points to needed direction. Usually there are some `action` with the same direction but with different distance values - one point, ten points, etc. These `action` can be bound to the same key but to different shift levels. It means that press such key alone you will get one-point movement but being pressed with `Shift` key the same key will cause more long movement per one key press.
- In mouse button press `action` you can specify "repeat counter" besides button number. It means that by key one press you can produce double-click (or triple or more).
- Also there is variant of such action that not only press mouse button but leaves it logically pressed after key release (as all `Lock` keys do) It means that with such action you can "press mouse button" then move pointer and then "release mouse button" by second press of the same key.
- And finally, note that mouse can have up to 5 buttons and with multi-click and lockable variants it could happen that you will need many different keys for muse buttons. To reduce their number XKB has a `default button` term. To deal with this button there is special `action` that allow specify concrete button as default button or relative change of current default button number. Using last one you can change current default button in cycle by one key. And in all "mouse button actions" you can specify that this action is related to button that is default button in current time. (There is only one problem - to remember what button is default now :-).

Also there are two modes of mouse pointer movement - the simple movement and the movement with acceleration. At single press there is not difference between these two modes. But if you will keep key pressed and it begin to autorepeat so in normal mode pointer will be moved on the same number of pixels (on value specified in action arguments). But in `accelerated mode` size of one step will grow from step to step.

This acceleration process has some additional parameters that are saved in XKB internal variables (are the part of XKB state). (I should note that accelearted mode has own autorepeat parameters - delay between physical key press and autorepeat begin and time interval between autorepeat events). So these numeric parameters are:

- `delay` - delay (in milliseconds) between key first press and autorepeat first event.
- `interval` - interval (in milliseconds) between autorepeat events.
- `maxspeed` - maximum speed (in pixels per event).
- `timetomax` - number of events after which speed become `maxspeed`. You can see that there is not explicit acceleration value. XKB calculates it from initial step size (specified in action arguments), `maxspeed` and `timetomax`.
- `curve` - acceleration "curve factor". The thing is that speed can grow not linearly only. In general speed grows proportionally to X`^(1 + curve/1000)` function. Thus with curve=0 growth is linear but with another values (from -1000 to 1000) growth has some curvature.

By default accelerated mode is active.

Mouse emulation switching on/off and movement mode choice can be performed by two [XKB control flags](#xkb-state-control-flags-xkb-controls) - `MouseKeys` and `MouseKeysAccel`.

I should note that by default all needed actions are described in the XKB configuration and are bound to `NUMPAD` keys. To switch on/off the mouse emulation mode you can use `Shift+NumLock` keys combination.

## 4.5. Bell features extension

It can seems that this part has not relation to keyboard.

Moreover, for users of computers where keyboard, display and "speaker" are independent devices such combination can looks very strange. But since in some hardware bell is placed in keyboard and produce `key_click` sound at every key press so `X`'s design consider that bell control is keyboard mode duty.

I should note that bell control presents in old (core protocol) keyboard module. With special requests to X-server application can change `key_click` parameters (tone, duration and loudness) and produce this sound when it needs.

The XKB module offers advanced bell features and allows not only cause `click` sound but play music fragment. Of course to provide such "music accompaniment" is too complex task for keyboard module. First aff all it needs some 'sound database' and the second it has to support many different hardware (sound cards).

Therefore XKB design assumes that there must exists special application ("juke-box") for sound play. And the XKB simply generates special event (instead og click sound) that can be delivered to any application as all other events. Juke-box has to say to X-server at start that it accepts some kind of events (in this case xkb `bell-events`).

Of course, if such music box presents its ability is not limited with bell sound with different tone/duration play. It would can play many music fragments from own database.

Therefore XKB `bell events` contains not sound parameters but simply some "sound name" (or "bell name"). And music box has to have some table where each bell name is bound to concrete music fragment.

So application working with XKB can request not simple bell but any sound specifying its name. Note that XKB doesn't perform any check of such sound names but simply retranslate them to juke-box.

Of course XKB not only retranslates "sound requests" from applications to juke-box but can request sound for own needs (when it changes own state).

# 5. XKB configuration files

## 5.1. Common notes about XKB configuration files language

*Source : http://pascal.tsu.ru/en/xkb/gram-common.html*

For a configuration description XKB uses a language similar to C program language.

A format of numeric and string constants usually match a format of C language constants.

String constants are char sequences bounded with 'double quotes' (for example - "Num Lock"). Also inside such constants one can use 'special symbols' in C-like notation - \r, \n, \t, \v, \b, \f or by octal codes - \0**.

Numeric constants can be written in decimal (for example - 123), hexadecimal (0x123, 0xff) and octal (033) formats.

The main difference from C language is that small and capital letters in key words aren't distinguished (language is 'case insensitive'). It means that for example `SETMODS`, `SetMods`, `setMods` and `setmods` mean the same.

### 5.1.1. Statements that are common for all file types

Each file or section consists of statements (declarations, instructions, definitions).

What statements are legal in particular file depends on 'File Type' (or component type).

Though there are some words that can be used in files (sections) of any type.

#### 5.1.1.1. `include` statement

Of course, it means that some portion of text must be inserted into this section from other file (section). Note that argument of this statement can be not a single file (section) name but a more complex string. For example

```c
include "en_US(pc104)+ru" 
```

Of course, all words in such string (concatenated with plus sign) must be names of existent files and their internal sections. And each such file must have a type the same as the current section (where 'include' statement occur) has.

#### 5.1.1.2. Merge mode

Before each single section there can be additional words that defines 'how to add' this section to a common configuration. Their name is merge mode.

That mode defines what a program has to do if a similar section already presents in the common configuration and a new declaration conflicts with a previous one. For example such declaration can be a keycode name definition (xkb_symbols type section) for scan-code that is already defined (and named) or a modifier behavior description (xkb_compat type) for a modifier that is already described.

Thus a merge mode can be one of :

- `augment` if two declaration conflicts keep old declaration and ignore new one;
- `override` change old declaration to new one;
- `replace` in many cases is the same as `override` but for `xkb_symbols` type section its meaning is slightly different. Since every keycode has whole array of possible values - `keysyms` (which value will be selected depends on a modifiers state), different declarations for the same keycode may describe values for a part of array cells only. If new declaration describes a few sells only and merge mode is override it means that these a few cells must be overridden but all other cells must be unchanged. But if a merge mode is replace it means that the whole old array must be removed and replaced by array from the new declaration (even if it is incomplete).
- `alternate` is allowed for xkb_keycodes type sections and means that if a new keycode name conflicts with an old one, consider it as a 'keycode alias' (another one name for the same keycode).

#### 5.1.1.3. More details about `include` statement

Lets return to include statement. If declaration from a section that must be inserted conflicts with existing declarations a merge mode override is assumed by default (if inside file this section is not 'marked' with another merge mode). The same defaults are used if in the include argument string there are more then one file and additional files are concatenated with plus sign.

But if `|` sign instead of plus sign is used it means that next file must be added with augment merge mode (of course some declarations in the file can have own merge mode).

Also each "merge mode" name (except alternate) can be used instead of `include` word. E.g. instead of

```c
include "group(toggle)" 
```

one can use for example

```c
replace "group(toggle)" 
```

statement.

You guess it means that all declaration from `group(toggle)` section must be inserted in the current section but merge mode for all declaration from new section must be replace (not override as by default).

## 5.2. Common structure of XKB configuration files

*Source : http://pascal.tsu.ru/en/xkb/gram-file.html*

The XKB configuration file can have one of three forms:

- [Simple configuration.](#simple-configuration)
- [Set of simple sections.](#set-of-complex-sections)
- [Set of complex sections.](#set-of-complex-sections)

### 5.2.1. Simple configuration

If file contain the "simple configuration" there must begins from heading like

```c
[ Flags ] FileType [ Name ]
```

after which instructions follows. For example:

```c
xkb_keyУodes <TLDE> = 49; <AE01> = 10; .......
```

### 5.2.2. Set of simple sections

But often another form is used that is sequence of "simple sections". In such file all instruction are grouped to blocks or section that are bounded by figure brackets `{...}`. And each section must be terminated by semicolon sign `;`.

Each section has own heading the same as for "simple configuration" file.

```c
[ Flags ] FileType [ Name1 ] '{' [ instructions ] '};' [ Flags ] FileType [ Name2 ] '{' [ instructions ] '};' ...
```

For example:

```c
xkb_symbols "basic" {....}; xkb_symbols "us" {....}; ....
```

### 5.2.3. File types

Both mentioned formats uses the same File Types. It can be one of five words:

- `xkb_keycodes` - file (or section) that contains names to scan-code numeric values assignments.
- `xkb_types` - file where key types are described (key type defines how many shift levels one key has in dependence on modifiers state).
- `xkb_compat` - file that describe modifiers behavior.
- `xkb_symbols` - keyboard map itself that describes all possible symbols for each keycode.
- `xkb_geometry` - describes keys and indicators physical placement on keyboard.

Note that if file consists of some sections all sections must have the same type. But, of course, they have different names.

Name in heading is any character string in double quotes.

You can see that `FileType` in headings must presents always but `Name` can be omitted. Of course, if file is "simple configuration" or contains only one section the name presence is not necessary. To refer to this section in X-server configuration file the file name specifying is enough.

But if there are some sections in one file they has to have different names. To refer to particular section it can be specified like

```c
file_name(section_name)
```

for example:

```c
us(pc104)
```

### 5.2.4. Flags

Each heading can contain some flags such as:

- `default` - this flag makes sense when file consists of more than one section. It marks one of sections (one only !) as "default section". It means that if somewhere this file name specified without section name namely this marked section has to be taken.
- `partial` - means that this section is not full description but some part only. For example it can be `xkb_symbols` type section that contains only "numpad key" description or it can be `xkb_geometry` type section that describes only indicators placement.
- `hidden` - means that definitions from this section are invisible in "normal state" and will become visible when XKB internal state will be changed. For example it can be `xkb_symbols` type section that contains keypad symbols that will be generated when `Num_Lock` modifier is set.

The next flags makes sense only for `xkb_symbols` type files and sections. They only marks kind of symbols this section contains.

- `alphanumeric_keys` - alphabetic and numeric keys,
- `modifier_keys` - modifiers (Control, Shift, Alt, Meta, etc.),
- `keypad_keys` - keypad keys,
- `function_keys` - F1, F2, etc. keys
- `alternate_group` - symbols from any national alphabet.

I should note that X-server (or `xkbcomp` program) can use only `default` flag because it can help to choose needed section. All other flags are needed rather for users for navigation in lot of files and sections.

By the way, complete list of all sections with their flags you can find in *.dir files inside `{XROOT}/lib/X11/xkb` directory. These files names reflects XKB file types - `keycodes`, `types`, `symbols`, etc. Flags in these files are represented by one letter that is first letter in flag name.

### 5.2.5. Set of complex sections

And finally lets consider third type of configuration file that is sequence of "complex sections". Each "Complex section" has form the same as "simple section":

```c
[ Flags ] ComplexType [ Name ] '{' Section { Section } '};'
```

but contains not instruction but blocks of simple type sections. For example

```c
xkb_keymap "complete" { xkb_keycodes {...}; xkb_types {...}; xkb_compat {...}; xkb_symbols {...}; xkb_geometry {...}; };
```

Like simple sections file this file can contain some sections of the same type but with different names (one of sections can be marked by `default` flag).

There are three "complex types":

- `xkb_semantics` - such section MUST contain `xkb_compat` type section and CAN contain `xkb_types` type section also.
- `xkb_layout` - MUST contain `xkb_keycodes`, `xkb_types` and `xkb_symbols` types sections and CAN contain `xkb_geometry` type section.
- `xkb_keymap` - most complete type, MUST contain all types that must contain both previous type sections (`xkb_keycodes`, `xkb_types`, `xkb_compat`, `xkb_symbols`) and additionally CAN contain types that are optional for both previous types sections (it is only `xkb_geometry` type).


## 5.3. File of type `xkb_keycodes`

*Source : http://pascal.tsu.ru/other/xkb/gram-keycodes.html + automatic translation by Copilot*

These files (blocks) have a very simple grammar. They simply assign symbolic names to all scan codes, which are then used in files of type `xkb_symbols` to assign all possible values to each "physical" key.

It should be noted that the scan codes used in them have a rather distant relationship to the "physical" scan codes read from the "hardware" keyboard controller. First, the X server does not read scan codes directly from the controller registers, but obtains them from the corresponding drivers (for example, the XFree86 server running on a FreeBSD machine obtains all codes from the "system console" driver - `syscons`).

And, moreover, the X server itself translates these codes into its own "unified" scan codes, which do not depend on the architecture ("hardware" and "software") of the system.

Therefore, when choosing a suitable `xkb_keycodes` table, you should be guided by the type of X server you use. Thus, for a server from the XFree86 "family", the most correct approach is to use keycodes definitions corresponding to the set of scan codes produced by XFree86.

Four types of declarations can occur in an `xkb_keycodes` file.

- [Variable Declaration](#variable-declaration)
- [Key Name Declaration](#key-name-declaration)
- [Key Alias Declaration](#key-alias-declaration)
- [Indicator Name Declaration](#indicator-name-declaration)

### 5.3.1. Variable Declaration

Two variables can be defined in an xkb_keycodes file - `minimum` and `maximum`.

They specify the `minimum` and `maximum` values for scan codes. Naturally, all scan codes that will be used to assign symbolic names must "fit" within the range between `minimum` and `maximum`. Generally speaking, a "variable declaration" has the form:

```c
variable_name '=' Expression ';'
```

Therefore, to the left of the '=' sign there must be either the word `minimum` or `maximum`. And on the right there may be any arithmetic expression (only here - why ?), which can be evaluated at the file "parsing" stage and produce a constant of type `INTEGER`.

### 5.3.2. Key Name Declaration

The main declaration used in files of this type.

It has the form:

```c
KEYNAME '=' Expression ';'
```

`KEYNAME`, generally speaking, is simply some string of characters (string), valid in the C language. It differs only in that it is enclosed in "angle brackets" — the characters `<` and `>` — and must be no longer than 4 characters.

For example,

```c
<AE01> = ... ;
```

The `Expression` on the right-hand side of the declaration may be any arithmetic expression valid in the C language. That is, it may contain the operations `+ - / *` and "round" brackets, while the operands may be numeric constants in decimal, hexadecimal and octal forms (in terms of C language).

Naturally, this expression must be "evaluable" at the file "parsing" stage. (? probably, previously defined variables - `maximum` and `minimum` - can be used in this expression).

### 5.3.3. Key Alias Declaration

These declarations have the form

```c
'alias' KEYNAME '=' KEYNAME ';'
```

They serve simply to give one scan code several different names.

### 5.3.4. Indicator Name Declaration

Actually, these declarations have nothing to do with scan codes, but, since they are also directly related to the "hardware", the most suitable place for them is in files of this type.

Note that in the XKB module, there are 32 indicators. Some of them are displayed on the keyboard LEDs (usually - the first three) and are "physical" indicators. The others are not displayed in any way on the "physical" keyboard, but can be represented by special programs (`xkbvleds`, `mxkbledpanel`). Therefore, they are called "virtual indicators".

The behavior of these indicators ("physical" and "virtual"), that is - in which cases to turn them on/off, is described in other files - `xkb_compat`.

In files of type `xkb_keycodes` they are only given symbolic names, which are then used in files of type `xkb_compat` and `xkb_geometry` to specify an indicator.

An indicator name declaration has the form

```c
'indicator' INTEGER '=' STRING ';'
```

or

```c
'virtual indicator' INTEGER '=' STRING ';'
```

Here, `INTEGER` is a numeric constant of type INTEGER. It simply defines the indicator number. Usually, the first three indicators are "physical" (the `NumLock`, `CapsLock` and `ScrollLock` LEDs on the keyboard), the others - from 4 to 32 - are "virtual" (that is, they are not displayed in any way on the "physical" keyboard).

`STRING` is an arbitrary string of characters in "double quotes".

I should also note that this name not only serves to identify a particular indicator in other XKB configuration files, but is also stored in the internal structures of the XKB module and can later be read from there by the corresponding programs (which display an "indicator panel" or draw the "geometry" of the keyboard).

### 5.3.5. Example of a file of type xkb_keycodes

```c
default xkb_keycodes "xfree86" {
    minimum= 8;
    maximum= 134;
    <TLDE> = 49;
    <AE01> = 10;
    <AE02> = 11;
    .......
    indicator 1 = "Caps Lock";
    indicator 2 = "Num Lock";
    indicator 3 = "Scroll Lock";
    virtual indicator 4 = "Shift Lock";
    virtual indicator 5 = "Altrnate Group";
    alias <ALGR> = <RALT>;
};
```

## 5.4. The `xkb_types` type file

*Source : http://pascal.tsu.ru/en/xkb/gram-types.html*

This file contents describes rules of shift level computation that are used in symbols map.

I should remind that to each `keycode` (key scan-code) can be bound from one to four one-line table of `symbols` (symbol code). Such one-line table must be chosen according to current `group number` and concrete symbol in table must be chosen according to `shift level` value.

Usually different groups are used for different alphabets and different levels are used for small/capital letters. But note that XKB allow to have up to 64 `shift levels`.

So the `xkb_types` type file contents describes shift level dependence on state of modifier keys (`Shift`, `Control`, `Alt`, etc.). Strictly speaking this file describes `key types`. Each type has any name and type description consists of rules for level calculation.

Then these types are used in `xkb_symbols` type files where for each group table bound to keycode its own `key type` can be specified. But note that for most groups there are "default types" already defined so in most symbols maps you will not find explicit key type specifying.

The `xkb_types` type files can contain records:

- [Virtual modifiers declaration](#virtual-modifiers-declaration)
- [Key type description](#key-type-description)

### 5.4.1. Virtual modifiers declaration

Such record simply itemizes virtual modifiers names that cam be met in followed key type descriptions.

I should remind that there are eight "traditional" modifiers (`Shift`, `Lock`, `Control`, `Mod1`-`Mod5`) named in XKB as "real" modifiers. And additionally XKB can have up to 16 own modifiers named as "virtual" modifiers. Usually their names are `NumLock`, `ScrollLock`, `Alt`, `AltGr`, etc.

Modifiers are bound to keys in `xkb_symbols` type files.

Any key type description can use both real and virtual modifiers. Since real modifiers always has standard names it is not necessary to declare these names any where but virtual modifier name can be any so it can be declared before using in key type descriptions.

Virtual modifiers declaration looks simple:

```c
'virtual_modifiers' modifiers_list ';'
```

where `modifiers_list` is a simple sequence of modifiers names divided by comma. 

For example, line

```c
virtual_modifiers NumLock, Alt;
```

means that besides real modifiers also virtual modifiers `NumLock` and `Alt` can be used in key type descriptions.

### 5.4.2. Key type description

This record looks like:

```c
'type' TypeName '{' Instructions '};'
```

`TypeName` is any STRING type constant (or string of symbols in double quotes). This name is used in `xkb_symbols` files for key type specifying.

And `Instructions` are some records that looks like value to variable assignment. Each single instruction must be terminated by semicolon.

Instruction inside key type description can be:

- [`modifiers = ...;`](#modifiers)
- [`map[...] = ...;`](#map)
- [`level_name[...] = ...;`](#level_name)
- [`preserve[...] = ...;`](#preserve)

#### 5.4.2.1. `modifiers`

This instruction simply itemizes real and virtual `modifiers` that are used for level computation in this concrete type. If there are more that one `modifier` they are concatenated by plus sign.

For example:

```c
modifiers = NumLock;
```

or

```c
modifiers = Shift+Lock;
```

#### 5.4.2.2. `map[...]`

Namely this instruction describes what level value match to each modifier or their combination. So inside square brackets modifier or combination is specified and at right side of assignment corresponded level value is placed. For level value one can use "level names" (`Level1`, `Level2`, etc.) or simply numeric value. (The `xkbcomp` program understands level names from `Level1` to `Level8` only. So if you need level value more than eight you need to specify it as number.)

Also as modifier name the special word `None` can be used. It means that this instruction defines what level value match to state where all modifiers are inactive.

For example:

```c
map[None] = Level1;
```

means that if none of modifiers are set the `Level1` value must be chosen.

```c
map[Shift] = Level2;
```

means that if `Shift` is set (and nothing else) the `Level2` value must be chosen.

```c
map[Control+Alt] = Level3;
```

means that if both `Control` and `Alt` modifiers are active the `Level3` value must be chosen.

Note that in the last example it can be that each of `Control` and `Alt` modifiers separately doesn't match to any level value but only pressed together can change level. In such case instructions with `map[Control]` and `map[Alt]` will be absent.

But `map[None]` usualy presents in each key type description.

#### 5.4.2.3. `level_name[...]`

This instruction assigns any symbolic name to each level described in this key type. So inside square brackets level value (`Level1`, `Level2`, etc.) must be specified and at right side any symbols string (in double quotes) must be placed.

For example :

```c
level_name[Level1] = "Base"; level_name[Level2] = "Shifted";
```

(`levelname` word can be used instead of `level_name`).

I should mention that for XKB work these names (and so these instructions) doesn't make sense. They can be used by application that shows keyboard state. But on the other hand X-server "don't like" incomplete description and outputs error messages if level names are absent in type description.

#### 5.4.2.4. `preserve[...]`

This instruction needs additional explanation.

Remind that X-server sends to application some message about key press or release event. This message contain keycode and "state" that is set of modifiers.

Then this message must be converted to symbols by appropriate `Xlib` subroutines using keycode and modifiers set.

In `Xlib` there are some subroutines that process this message step by step. Each subroutine performing own step can use only part of modifiers. To avoid any "side effects" each step subroutine cleans modifiers that it has used from modifiers set.

But in the same time in some cases such behavior is undesirable and one of modifiers must be considered by more than one subroutines.

Namely for such cases instruction `preserve` can be used. There "preserve" means "preserve modifier in state".

In this instruction in square brackets modifier (or their combination) must be specified and it must be the same as in one of `map[...]` isnructions. In right part one has to specify modifier (or combination) that has to be preserved.

Note that combination in brackets must be exactly the same as in one of `map[...]` instructions.

The point is that `preserve[...]` instruction isn't independent one. In XKB internal data it is continuation of corresponded `map[...]` instruction.

But in right part there can be only part of modifiers (or only one modifier). It means that this level will be chosen when all needed modifiers are active but only modifier specified in right part has to be preserved.

Also note that in right side as modifier name the `None` word can be used. It means that none of modifiers has to be preserved. But since it is default behavior (don't save any modifiers) such instructions doesn't make sense and can be omitted.

### 5.4.3. Predefined types

The XKB module already has for key types defined as "default types":

- `ONE_LEVEL` - for keys that has only one symbol independently on any modifiers state (`Enter`, `Escape`, `Space`, etc.)
- `TWO_LEVEL` - for keys with two levels (but non-alphabetical), the second level can be chosen by `Shift` modifier but this type keys doesn't depends on `Lock` modifier state. They are keys like 1/!, 2/@, 3/#, etc.
- `ALPHABETIC` - for alphabetical keys. They have two levels (small and capital letters) but in difference from `TWO_LEVEL` keys these keys depends on `Shift` state and on `Lock` state too.
- `KEYPAD` - keypad keys. Theses keys have two levels too. But they depends on `NumLock` and `Shift` modifiers state.

Note that the number of cells in symbols table in key description (in `xkb_symbols` file) has to be the same as number of levels in key type description for this key.

Therefore although you can redefine any of "predefined" types (changing modifiers or level names in description) but it's dangerous to change number of values in these types. If you need more levels for some keys you can invent new type for them.

Examples of key type description you can find in files from `{XKBROOT}/types/` directory.

And one example of new type invention and usage you can see in section [Example 1 - New type for the Enter key](#example-1---a-new-type-for-the-enter-key).

## 5.5. The `xkb_compat` type files

*Source : http://pascal.tsu.ru/en/xkb/gram-compat.html*

This file contents describes modifier keys behavior. Or in the other words how keyboard state changes when you press such keys.

I should remind that the XKB module has internal tables named `Xkb Compability Map`. This data consists of two parts:

- table of `interpretation`;

- four single variables that defines "real" modifiers that will indicate current group number for 'old' application (that doesn't know about "current group" field in key event).

An application can request X-server to change symbol to keycode binding. If the symbol is ordinary "printable" symbol there is no problem. But if it is "control" symbol that imply change of modifier, group number or XKB internal state the XKB module has to bind an "action" to corresponded place in keycode bound table. But "old standard" request has no information about "action" so XKB has to decide what action must be bound using own data.

And the `Xkb Compatibility Map` is used for this problem solution.

The `xkb_compat` type files can contain records:

- [Virtual modifier declaration](#virtual-modifier-declaration)

- [Interpretation description](#interpretation-description)

- [Group number to modifier mapping](#group-number-to-modifier-mapping)

- [Indicator behavior description](#indicator-behavior-description)

- [Defaults declaration](#defaults-declaration)

### 5.5.1. Virtual modifier declaration

As in `xkb_types` type files a virtual modifiers that can be used in followed instructions must be declared here. A real modifiers that can be used doesn't need to be declared because they have standard names. But the virtual modifiers can have any names therefore parser program need to know these names before all other instruction will be parsed.

Virtual modifier declaration looks like:

```c
'virtual_modifiers' modifiers list ';'
```

For example:

```c
virtual_modifiers NumLock, AltGr ;
```

### 5.5.2. Interpretation description

Each `interpretation` defines relation between some control `symbol` code and an `action` that the XKB has to perform at key pressing.

Internal structure that describes `interpretation` consists of fields :

- symbol code

- key action

- real modifiers set

- modifiers "match condition"

- autorepeat and lock flags

- virtual modifier for key

Of course, not all fields need to be filled.

The main fields are "symbol code" that defines symbol to which action has to be bound and "action" field that describes this action itself.

Also `interpretation` can contain filled "real modifiers" and "match condition" fields.

What these two fields are used for?

Remind that to each `keycode` a real modifier can be bound. Searching appropriate place for action binding the XKB can use not only control symbol code but these real modifiers placement too.

If these two fields isn't specified the XKB places `action` to the same key (to the same cell) where control symbol will be placed to.

But if these fields aren't empty the XKB before `action` placing compares modifier bound to `keycode` with "real modifiers set" specified in `interpretation`. The "match condition" defines how modifiers has to be compared (details see below).

Only if compare result is successful the `action` will be bound to keycode.

By the way, if these two fields are specified the `interpretation` can have not "symbol code". It means that the XKB can find place for `action` using compare result only. For example, `interpretation` can mean - "place the `action` to keycode that has `Lock` modifier bound independently on what symbol is bound to that keycode".

So... The "real modifiers" field is one or more modifiers.

And "match condition" is one of conditions:

- `AnyOfOrNone` - actually means that the real modifiers field doesn't make sense; this condition means that the keycode can have any of modifiers specified in the `interpretation` or none of them so it always is true.

- `NoneOf` - keycode must have no one of specified modifiers.

- `AnyOf` - keycode must have at least one of specified modifiers.

- `AllOf` - keycode must have all specified modifiers.

- `Exactly` - similar to previous one; keycode must have all specified modifiers but must have no one of other modifiers.

Also there is another one condition that can be used together with any of above conditions:

- `LevelOneOnly` - this condition is true if symbol has to be placed in first level of first group of keycode symbols table. Usually this condition is used if `interpretation` has to change keycode flags or virtual modifiers.

Of course, by default the "real modifiers" field is empty and "match condition" is `AnyOfOrNone`.

The fields "flags" and "virtual modifier" also can be moved into keycode description. Since such fields are common for whole keycode description (not for particular symbol cell) the `interpretation` that binds these fields to keycode usually contain `LevelOneOnly` condition.

Flags will be added to "key behavior" and "virtual modifier" will be placed to "virtual modifiers" field of keycode description (each keycode has these fields).

By default "virtual modifier" field is empty and "flags" field contains "autorepeat" flag. Thus, the `interpretation` whole description looks like:

```c
'interpret' symbol '{' description '};'
```

or

```c
'interpret' symbol '+' modifier '{' description '};'
```

or

```c
'interpret' symbol '+' condition '(' modifiers ') {' description '};'
```

For example:

```c
interpret Num_Lock {...}; interpret ISO_Level2 + Shift {...}; interpret ISO_Lock + AnyOf(Lock+shift) {...};
```

- If in heading only symbol code is specified it means that the match condition is `AnyOfOrNone` and real modifier field is empty.

- If one has specified symbol code and modifier name (but no conditions) it means that condition is `Exactly`.

- If condition is specified the string inside parenthesis is list of modifiers or special word `all`. You guess that the last one means "all modifiers".

- Also instead of condition and modifiers list you can use word `Any`. It means the same as `AnyOf(all)`.

- And as I already said, if interpretation has modifiers list and condition the symbol code can be absent. In this case the symbol name in heading must be replaced with word `Any`. \
For example: 

    ```c
    interpret Any + Any {...};
    ```
    means that this interpretation has to be applied to each keycode that have any real modifier.

Instructions inside interpretation description looks like assignment instruction:

- [`useModMapMods = ...;` or `useModMap = ...;`](#usemodmapmods)

- [`repeat = ...;`](#repeat-and-locking)

- [`locking = ...;`](#repeat-and-locking)

- [`virtualModifier = ...;` or `virtualMod = ...;`](#virtualmodifier)

- [`action = ...;`](#action)

#### 5.5.2.1. `useModMapMods`

Is used for specifying `LevelOneOnly` condition. If a word in right side is `level1` or `levelone` the condition has to be checked. But words `anylevel` or `any` means that the condition has to be ignored. By the way, by default this condition has to be ignored, so lines like

```c
useModMapMods = anylevel;
```

doesn't make sense.

#### 5.5.2.2. `repeat` and `locking`

These instruction are used for specifying "autorepeat" and "locking" flags. The word in right side must be name of logical value - True or False.

For example:

```c
repeat = True; locking = False;
```

#### 5.5.2.3. `virtualModifier`

This instruction defines a virtual modifier for keycode. Since such modifier is attribute of keycode (not of particular symbol), the interpretation with `virtualModifier` usually uses `LevelOneOnly` condition.

A word in right side is name of any virtual modifier.

For example:

```c
virtualModifier = AltGr;
```

#### 5.5.2.4. `action`

This instruction describes an action. More details about format of action description you can read in [XKB configuration file : Actions description](#actions-description)

Here I only note that the action field can be empty. If interpretation is needed for binding flags or virtual modifiers only its description can looks like:

```c
interpret ... { repeat = False; locking = True; action = NoAction(); };
```

### 5.5.3. Group number to modifier mapping

I should remind that group number occupies two bit field in XKB internal state and in key event message. But old application know nothing about XKB groups and this two bit field in event. Such application decides that group (remind that old keyboard module has two "group" too) is changed using one of modifier.

Therefore for such application the XKB needs to map group number value to some modifier state.

For each value (from one to four) separate modifier can be used. (But usually for all groups except first one modifier is used.)

This declaration looks simply:

```c
'group' group number '=' modifier ';'
```

For example:

```c
group 2 = AltGr;
```

### 5.5.4. Indicator behavior description

Although indicators behavior has no relation to `compatibility map`, they also are described in `xkb_compat` type files.

I should remind that the XKB can manage up to 32 indicators. The first 3-4 ones (in dependence on hardware type) match to real LEDs on keyboard. All other indicators are "virtual" and can be showed by spacial programs.

In `xkb_keycodes` type file the a symbolic names are assigned to each used indicator (specified by number).

And `xkb_compat` type file describes how these indicators behave in dependence on keyboard state. Remind that ...

First of all, indicators can reflect state of

- modifiers,

- group number,

- XKB control flags.

And since first two "state components" are distributed to three variables (`base`, `locked`, `latched`) particular indicator can be bound to any of these variable or to their "effective" (summary) value.

I should note that one modifier can reflect simultaneously changes of some modifier and a group number and a control flag. (Don't ask me what it can be needed for :-).

And the second point is that the indicator also can be switched by application. Thus describing indicator we can allow/deny such "external" switching and describe "feedback" (it means that when program changes indicator state the reflected "state components" also has to be changed).

The indicator behavior whole description looks like:

```c
'indicator' indicator_name '{' description '};'
```

Here `indicator_name` is symbolic name (in double quotes) assigned to the indicator in `xkb_keycodes` type file.

And `description` consists of instructions that looks like assignment instruction.

They can be one of:

- [`modifiers = ...;` or `mods = ...;`](#modifiers-groups-and-controls)

- [`groups = ...;`](#modifiers-groups-and-controls)

- [`controls = ...;` or `ctrls = ...;`](#modifiers-groups-and-controls)

- [`whichModState = ...;` or `whichModifierState = ...;`](#whichmodstate-and-whichgroupstate)

- [`whichGroupState = ...;`](#whichmodstate-and-whichgroupstate)

- [`allowExplicit = ...;`](#allowexplicit)

- [`drivesKeyboard = ...;`](#driveskeyboard) (has lot of synonyms, see below)

- [`index = ...;`](#index)

#### 5.5.4.1. modifiers, groups and controls

These ones define what "state components" the indicator has to reflect.

Thus, value in right side must be

- for `modifiers` - one modifier name or some modifiers names concatenated by plus sign `+`;

- for `groups` - group number;

- for `controls` - control flag(s) name.

Note that the group number can be specified ...

- as simple numeric value;

- as names - `group1`, `group2`, etc.;

- as special word `none` (0) and `all` (0xFF);

- and finally, as simple math expression, for example `All-1` ("all except the first one").

#### 5.5.4.2. `whichModState` and `whichGroupState`

Since modifiers set and group number are distributed to three separate variable (`base`, `locked`, `latched`) these instructions are needed to specify which variable state must be reflected by indicator.

The word in the left part can be

- `base` - reflect change of needed modifiers or group number in `base` variable (`base Group` or `base Modifiers` respectively);

- `locked` - the same for `locked` variables;

- `latched` - the same for `latched` variables;

- `effective` - reflect changes of 'effective' values (that means sum of all three variables);

- `any` - reflect changes in any of all three variables; Note that for modifiers set (`whichModState`) this condition is equal to `effective` because setting of some modifier in any of three variable will cause its setting in 'effective' set.

- `none` - "nowhere". Such instruction can make sense if you need to cancel indicator binding to modifier or group made in some another file.

By default (if `which...state` isn't specified) `effective` value implied.

#### 5.5.4.3. `allowExplicit`

It is logical flag that allow/disallow applications switch on/off indicator. The point is that any application (for example, `xset` with `led` option) can send request to change state of indicator. And this flag is used for set/unset the indicator protection against such changes.

Note that even if allowed such request changes indicator state only but XKB state (group, modifier, control flag reflected by this indicator) will stay unchanged.

Since this `allowExplicit` is boolean flag it can be specified in form

```c
allowExplicit = True; or allowExplicit = False;
```

or in short form

```c
allowExplicit; (is equivalent to 'allowExplicit = True;' )
```

or

```
!allowExplicit; (is equivalent to 'allowExplicit = False;')
```

By default its value is `True`. It means that all application is allowed to change indicators.

#### 5.5.4.4. `drivesKeyboard`

It has many synonyms - `drivesKbd`, `ledDrivesKbd`, `ledDrivesKkeyboard`, `indicatorDrivesKbd`, `indicatorDrivesKeyboard`.

It is also boolean flag that force the XKB to make 'feedback' between indicator and keyboard state. It means that if this flag is set (and `allowExplicit` too) and an application changes indicator state the XKB has to change own state components related to this indicator.

Note that:

- it will change components specified by `modifiers`, `group` or `controls` instruction (usually only one of such components is bound to indicator);

- instructions `whichModState` or `whichGroupState` points - in which of variables (`base`, `locked`, `latched`) the modifier or group number must be changed.

Herewith if `which...state` is `none`, `base` or `any` it will not have any effect. And `effective` in this case is equivalent to `locked`. Remind that by default `which...state` value is `effective` so if `which...state` isn't specified for the indicator all changes will be made in `locked Group` or `locked Modifiers` variable respectively.

As for `allowExplicit` flag the `drivesKeyboard` declaration looks like:

```c
drivesKeyboard = True; (or simply - drivesKeyboard;)
```

or

```c
drivesKeyboard = False; (or simply - !drivesKeyboard;)
```

#### 5.5.4.5. `index`

This instruction allow to specify number of indicator (physical or virtual one). Normally a relation between indicator name and its number is set up in the `xkb_keycodes` type file. But you can specify it here.

### 5.5.5. Defaults declaration

This declaration is optional and allow specify some field (instruction) for all next record such as `interpret` or `indicator`. Usually such declaration are placed at the begin of file or begin of separate section.

The looks like assignment where left side looks like 'field of structure' in C language.

For example,

```c
indicator.allowExplicit = False;
```

means that in all next `indicator` descriptions the `allowExplicit` flag imply `False` value (of course, if such instruction isn't specified explicitly in the description).

The first word in left side (before period sign) must be:

- `interpret` - if it is defaults for `interpret` description;

- `indicator` - if it is defaults for `indicator` description;

- or name of `action` that can occur in some of interpret description. In this case the instruction declare default values for particular field in the action description. \
  For example,

    ```c
    SetMod.clearLock = True;
    ```
    (more details about action description and possible fields see in [XKB configuration files : Actions description](#actions-description))

## 5.6. The `xkb_symbols` type file

*Source : http://pascal.tsu.ru/en/xkb/gram-symbols.html*

It is main part of the XKB configuration description. Namely these files contain a "symbols map" for keyboard. It means that such file defines for each physical key (its scan-code) a set of all possible symbols (keysyms) that can be omitted in dependence on current "keyboard" state (`group` number and state of `modifiers`).

Remind that each key has a symbols table. Such table is divided to `group` sub-tables that will be chosen in dependence on current `group number` in keyboard state. Each `group` sub-table in own turn is divided to a `shift level` and the level choice depends on key `type` and modifiers state.

Remind also that different keys can have different number of groups and different groups of the same key can have different number of levels.

Besides symbol table some of keys can have analogous table of `actions`. Although usually `actions` are bound not to keys itself but to special symbols (in `xkb_compat` type files).

Before considering this file grammar lets remember what other data (description fields) besides `symbols` and `actions` can be bound to key scan-code. Generally all these fields have values for default so usually you will not find their specification inside the `xkb_symbols` file. But if you need you can specify them here explicitly.

Each scan-code description have :

- common `key type` - types are described in `xkb_types` type files and define dependence of `shift level` on modifiers state. Note that each group sub-table can have own `type`. But if all groups for this key have the same type it can be specified once as common for all groups.
- `adjustment method` for group number - remind that some keys can have number of groups less then other keys have. The XKB adjusts group number if it comes out of bounds but the bounds in this case means maximum value of group number used in all key descriptions. Therefore at pressing such few-group key it is possible that for this key even adjusted number is 'out-of-bounds'. In this case the number must be adjusted additionally specially for this key. The methods itself are the same as 'global' ones (see The [XKB internals : "Keeping in range" methods...](#keeping-in-range-methods-for-group-number)).
- `autorepeat` - a boolean flag that defines - need it key autorepeating or no;
- `key 'behavior'` - it is set of flags and one additional argument that defines ...
    - `locking` - if key is lockable it means that after the first press/release the key stays logically down (and keyboard emits key press event only) and after second press it become released and keyboard emits key release event only.
    - `radio-group` - the key belongs to some radio-group and 'additional' argument in this case is radio-group number. Remind that all keys in one radio-group are interdependent. It means that at press one of such keys it become 'locked' but all other become released.
    - `allow release all keys` (`allow none`) - this flag makes sense for radio-group members. Without this flag at least one of radio-group members must be in pressed state and to release it you need to press another one key from the radio-group which in own turn become pressed. But with this flag you can release key simple pressing it second time. Tust such mode `allow none` of radio-group members is in pressed state.
    - `Overlay 1` - defines that key belongs to overlay group of keys. If in the XKB `control flags` a `Overlay1` flag is active so this key generates another scan-code (`keycode`) which specified by `additional argument`.
    - `Overlay 2` - the same as previous flag but the behavior of key with this flag depends on `Overlay2` `control flag`.
    - `permanent` - this flag can be combined with any other flag and means that corresponded behavior is supported by hardware and the XKB module don't need to emulate it. (For example, some keyboard allow to forbid autorepeat for separate key. In this case the XKB has to send special command to hardware at symbols map loading and then don't care about suppress unneeded key press events.)
- `virtual modifier` - this modifier can be used as argument for an `action` bound to the key (of course, if key has any actions). I should note that generally these `virtual modifiers` are specified not in the `xkb_symbols` file but in `xkb_compat` ones (where `actions` are specified).
- `Exceptions set` - it is set of flags that protects the key description against `interpretation` performing (changing `actions` binding when symbols-to-keycodes binding was changed). By these flags one can forbid the whole interpretation or some its parts performing - changes of `virtual modifier`, `autorepeat` flag or `lock` flag.
- and the last, in a separate table one can specify binding of real modifiers to scan-codes. If the `real modifier` (one of 'core protocol' modifiers) is bound to some key its state will be changed automatically (none `actions` are needed) at key press/release. Also real modifiers-to-scan-code binding can be used by XKB when it search appropriate key for the `interpretation` applying.

### 5.6.1. Declaration in xkb_symbols type file

The records in such type file can be:

- [Virtual modifier declaration.](#virtual-modifier-declaration-1)
- [Group name declaration.](#group-name-declaration)
- [Key description.](#key-description)
- [Real modifier to key binding.](#the-real-modifiers-binding-description)
- [Defaults declaration.](#defaults-declaration-1)

### 5.6.2. Virtual modifier declaration

This instruction simply declare list of virtual modifiers names which can be met in any next records.

It looks like

```c
'virtual_modifiers' list of modifiers ';'
```

Remind that virtual modifiers can be used in the `action` description or as attribute of the key description. At the same time usually neither action description nor 'virtual modifier field' are specified in the `xkb_symbols` type files (generally they are specified in the `xkb_compat` type file). So your will hardly find such instruction in any 'standard' `xkb_symbols` file.

### 5.6.3. Group name declaration

This instruction assigns to group some symbolic name. The name of group is short description of group map content. For the XKB itself this name is not needed but can be used by some special application that draws keyboard image or shows 'keyboard state'.

The instruction looks like

```c
'name[' group ']=' group name ';'
```

For example :

```c
name[Group1] = "English" ; name[Group2] = "Russian" ;
```

### 5.6.4. Key description

This is the main type of records in `xkb_symbols` type files. Namely this record describes symbols table (and action table if needed) bound to scan-kode.

It looks like

```c
'key' scan-code_name '{' descriptions '};'
```

Remind that the `scan-code_names` are declared in `xkb_keycodes` type files and it is string of any printable symbols (but no longer than four symbols) bounded by 'angle brackets'.

For example,

```c
key <LCTL> {...};
```

The 'descriptions' inside figure brackets are devided by comma. Note that it is namely comma but not semicolon that is used in other type records or files.

The 'description' can be :

- [`type = ...,` or `type[...] = ...,`](#type)
- [`locks = ...,` (`locking` is synonym)](#locks)
- [`repeat = ...,` (`repeats`, `repeating` are synonyms)](#repeat)
- [`groupswrap,` or `warpgroups,`](#groupswrap-groupsclamp-groupsredirect)
- [`groupsclanp,` or `clampgroups,`](#groupswrap-groupsclamp-groupsredirect)
- [`groupsredirect = ...,` or `redirectgroups = ...,`](#groupswrap-groupsclamp-groupsredirect)
- [`radiogroup = ...,`](#radiogroup-and-allownone)
- [`allownone = ...,`](#radiogroup-and-allownone)
- [`overlay1 = ...,` or `overlay2 = ...,`](#overlay1-and-overlay2)
- [`permanent...,`](#permanent)
- [`vmods = ...,` (`virtualmods`, `virtualmodifiers` are synonyms)](#vmods)
- [`symbols[...] = ...,`](#symbols)
- [`actions[...] = ...,`](#actions)
- [`[...]` only](#-only).

#### 5.6.4.1. `type`

It defines key `type`. The word in the right side must be name of one of types described in the `xkb_types` type file.

Note that since different groups table of the same key can have different types (remind, the type defines number of `shift levels` inside the group) this description in common case must looks like

```c
type[ group ] = type_name,
```

for example :

```c
type[ Group1 ] = "ONE_LEVEL", type[ Group2 ] = "ALPHABETIC",
```

But if all groups have the same number of levels and belong to the same type the group specification (together with square brackets) can be omitted. For example:

```c
type = "ALPHABETIC",
```

I should note that all keys have the `deafault group` value. So generally the type is not specified in key description.

At the same time there is one point (can be considered as bug) in these defaults. There is two similar types with two levels each - `TWO_LEVEL` and `ALPHABETIC`. Both types imply two levels and the levels choice depends on Shift modifier. But the `ALPHABETIC` type keys also depends on `CapsLock` key (I hope everybody know what such dependencies means). But by default only first group of each `alphabetic` key have `ALPHABETIC` type. If you will have made symbols map with any national alphabet (for example some kind of Cyrillic) placed into second group this second group will have `TWO_LEVEL` type. It means such key will depend on `CapsLock` when the keyboard is switched to the first group but the `CapsLock` will not have any effect for the same key when you will switch to your national alphabet. So in this case you need to specify the type for second group explicitly. (But you need not do it in each key description but can use 'defaults declaration'. [See below "Defaults declaration"](#defaults-declaration-1).)

#### 5.6.4.2. `locks`

It is boolean flag that defines must be this key 'lockable' or not.

Since it is boolean flag the word in the right side must be 'boolean value'. It can be `true`, `yes`, `on` if you need this key lockable or `false`, `no`, `off` otherwise.

Remind that this word can be combined with word `permanent`. It makes sense when keyboard hardware itself can make separate key lockable. In this case the XKB only sends special command to keyboard at the map loading and then do nothing with such key.

By default all keys are not lockable.

NOTE: You can answer that keys such as `CapsLock`, `NumLock` or `ScrollLock` behaves as lockable by default. It is right. But they use another mechanism. The point is that some actions behaves as lockable. It means that the key sends to the XKB both events - key press and key release. But if a symbol bound to this key is `Caps_Lock`, `Num_Lock`, etc. the XKB has to perform the corresponded action which filters out the release event at the first press and ignores the key press event at the second one. Thus this key behavior looks like 'lock key'. At the same time this key can have some other symbols that will be chosen if the key is pressed with some other 'modifier key'. In this case the key will not behave as lockable one. But if you specify 'lockability' in the key description it means that the XKB will filter out unneeded events (release event at the first press and press event at the second time) before any action processing and for any symbols (independently on any modifiers state).

#### 5.6.4.3. `repeat`

It is boolean flag that defines need this key autorepeat or not. As for previous flag the value in the right side can be `true`, `yes`, `on` if you desire autorepeat for the key and `false`, `no`, `off` otherwise.

Also the value can be `default`. The thing is that usually hardware performs autorepeat. So the XKB must not cary about emulate repeated events but more often it need to discard unnecessary events coming from keyboard for some separate keys. The `default` value means that the XKB has to leave autorepeat for hardware and do nothing (neither generate repeat events nor discard them).

By default all keys have value for `autorepeat` as `default`.

As for previous flag (`lock`) you can note that some keys don't generates autorepeat events even with default values. It is right too. And as in previous case another mechanism is working here. If key has any real modifier bound to the key the autorepeat events for this keys will be discarded (even before the XKB module) by keyboard 'core driver'. Thus you can remember it as simple rule - all modifier keys (`Shif`, `Alt`, `Ctrl`, etc.) are non-autorepeatable independently on what you specify in the key description.

#### 5.6.4.4. `groupswrap`, `groupsclamp`, `groupsredirect

These words defines "keeping in range" method for group number (see [The XKB internals : "Keeping in range" method](#keeping-in-range-methods-for-group-number)). Each word means own method and it makes sense to specify only one of them.

Flags `groupswrap` and `groupsclamp` are simple boolean variables. Therefore they can be specified as assignment with some logical value (`true`, `yes`, `on` or `false`, `no`, `off` in the right side) or in short form

```c
groupswrap, - implies "= True"
```

or

```c
!groupswrap, - implies "= False"
```

But the `groupsredirect` method needs one additional argument which means "what number redirect to". Therefore this method specification always looks like assignment where the right side part is group number. For example:

```c
groupsredirect = 1,
```

By default all keys have method 'wrap' (`groupswrap`).

#### 5.6.4.5. `radiogroup` and `allownone`

The first word being used in the key description means that the key is radio-group member. The number in the left side of assignment means number of such radio-group.

The radio-group number can be any in range 1-128.

WARNING: Old version of XFree86 (and probably other vendors X-servers) has bug in XKB that disallow to use 1 as radio-group number. It means that you can specify such number but it leads to server crash if will try to press such key. So it is more safe to use numbers from 2 up to 128.

The word `allownone` sets corresponded flag for radio-group and it is simple boolean variable. Note that `allownone` is attribute of whole radio-group but not some of its members. So you can specify it only once in any key description (of course, I mean the key that is member of this group).

By default there is not any radio-groups and their members.

#### 5.6.4.6. `overlay1` and `overlay2`

This instruction means that key belongs to one of two 'overlay group'. Remind that when the 'overlay mode' is active (the corresponded flag in in keyboard state is set) such key has to emulate press of key with another scan-code. Therefore on the right side of assignment there must be scan-code name which press has to be emulated. This name has the same look as scan-code name in the key description head and must be defined in the `xkb_keycodes` type file.

For example:

```
overlay1 = <XY01>,
```

By default there is not any overlay groups and their members.

#### 5.6.4.7. `permanent...`

This word can not be used alone but is a prefix for words `radiogroup`, `overlay1`, `overlay2`, etc. For example:

```
permanentradiogroup = ..., permanentoverlay1 = ..., permanentoverlay2 = ...,
```

It means that such behavior is provided by hardware and the XKB don't need to emulate it but only send corresponded setup commands to keyboard at map loading.

#### 5.6.4.8. `vmods`

This instruction defines virtual modifier (or set of modifiers) that has to be bound to key. The right side of assignment must be virtual modifier name (or list of names divided by plus sign).

Remind that generally virtual modifiers are bound not here but in the `xkb_compat` type files.

#### 5.6.4.9. symbols

It is the main part of the `key` description. It defines set of symbols for this key. One such instruction specifies the symbols set for one `group`. Therefore square brackets in the left side must contain name of group and the right side is list of symbols for all `shift levels` of this `group` (list must be bounded by square brackets too).

For example,

```c
symbols[Group1] = [ semicolon, colon ], 
symbols[Group1] = [Cyrillic_zhe, Cyrillic_ZHE],
```

The `symbols` here can be numeric codes of symbols (in decimal, octal or hexadecimal format) or special 'symbol names' (or `keysym` names).

Possible names of keysyms you can find in the `X11R6/include/X11/keysymdefs.h` file. But note that there names have prefix "XK_". Thus if you see in this file definitions like

```c
#define XK_Escape 0xFF1B 
#define XK_Delete 0xFFFF ....
```

it means that keysym names that can be used in the `xkb_symbols` file are `Escape` and `Delete`.

NOTE: If digits 0 - 9 are used as symbols they will be considered as names of symbols `0` - `9` but not as numeric codes.

The recent versions of XFree allow to use 'Unicode keysyms'. (Internally they are codes like 0x1000000+'unicode value'). Such symbols have names that looks like `U1234` where number after `U` letter is the symbol's Unicode value in hexadecimal representation. So you can specify such symbols as numeric code or as a special 'Unicode keysym name'. For example:

```c
symbols[Group1] = [ 0x100003a, 0x1000038 ], 
symbols[Group1] = [ U410, U430],
```

If one of shift levels is undefined and symbol there is not needed you can use a special 'empty symbol' name - `NoSymbol`.

#### 5.6.4.10. `actions`

Like previous instruction this one defines set of actions the key. It has the same look as symbols instruction but instead of symbols an action descriptions are used there.

For example:

```c
actions[Group1] = [ SetGroup(group=2), SetGroup(group=1) ],
```

Detail description of possible actions and their arguments you can read in [XKB configuration files : "Actions description"](#actions-description).

I mention only here that if one of levels don't need any actions you can use a special name for 'empty action' - 'NoAction()'.

#### 5.6.4.11. `[...]` only.

Often description of key consists of symbols lists only (in square brackets) without any words like `symbols[...] =`. Since usually most of keys need for description the symbols set only you can use a brief form of description.

For example, the description

```c
key <AE03> { [ 3, numbersign ], [ apostrophe, 3 ] };
```

is complete equivalent for

```c
key <AE03> { symbols[Group1]= [ 3, numbersign ], symbols[Group2]= [ apostrophe, 3 ] };
```

You see that the first pair of square brackets (with content inside) is interpreted as `symbols[...]` instruction for the first group, the second pair of brackets - as description for the second group and so one.

By the way, some `xkb_symbols` files can contain a partial description of full keyboard map. For example it can be some national alphabet symbols placed in the second group. Of course such files generally are used as addition to some other file (`xkb_symbols` type) that contains first group description.

For specifying that the symbols from this file must be loaded to the second group but the first group must not be touched you can use two ways:

- To specify group number explicitly in each key description:

  ```c
  key <AE03> { symbols[Group2]= [ apostrophe, 3 ] };
  ```

- or use 'empty brackets' for the skiped group:

  ```c
  key <AE03> { [], [ apostrophe, 3 ] };
  ```

### 5.6.5. 'Set of exceptions'

Remind that each key can have a 'set of exceptions' which prohibits change of action binding, `autorepeat` and `lock` flags and key's virtual modifier at `interpretation` processing.

Note that there are not special instructions for specifying these exceptions in the key description. But this set will be created implicitly in some cases:

- if the table of `actions` is specified explicitly in the key description the 'prohibition of whole interpretation processing' will be set;
- if the `repeat` flag is specified it prohibits its change at interpretation processing;
- if either `lock` flag or `radiogroup` membership are specified it prohibits changes of 'locking';
- and finally, if the virtual modifier is specified in the key description (`vmod` instruction) it prohibits changes of the virtual modifier (or set of virtual modifiers).

### 5.6.6. The real modifiers binding description

This instruction fills the internal XKB table `modmap` which describes relation between keys and real modifiers. Remind that these modifiers will be set on/off in the state field of the 'key event' automatically at the key press/release.

The instruction looks like

```c
'modifier_map' real_modifier_name '{' keys_list '};'
```

Synonyms `modmap` or `mod_map` can be used instead of `modifier_map` word.

The `real_modifier_name` there must name of one of real modifiers - `Shift`, `Lock`, `Control`, `Mod1`, `Mod2`, `Mod3`, `Mod4`, `Mod5`.

But `keys_list` can consist of either names of scan-codes (`keycodes`), for example:

```c
modifier_map Control { <LCTL>, <RCTL> };
```

or names of symbols (keysyms), for example:

```c
modifier_map Mod1 { Alt_L, Alt_R };
```

Since the internal `modmap` table is 'scan_code to modifiers' mapping, in the second case the XKB has to find scan-codes where specified symbols are bound to and then place these scan-codes into `modmap`.

Note that the same real modifier can be bound to many keycodes but not vice versa - many modifiers to one keycode. It means that scan-code name can appears in `modmap` instructions only once (the `xkbcomp` checks it). The same limitation is applied to keys specified `modmap` instruction by symbol names.

However the `xkbcomp` doesn't checks state where the same key one time is specified as keycode and another time - as symbol or represented by two different symbols bound to the same keycode. In this case ie is posible that more than one real modifier will be bound to key.

### 5.6.7. Defaults declaration.

This instruction defines the default value for some key attributes and looks like assignment to the 'field of structure' in the C language.

For example:

```c
key.repeat = no;
```

or

```c
type[Group2]="ALPHABETIC";
```

The first word (before period sign) in the left side must be `key` and the second one can be any of available in the key description - `type`, `locks`, `radiogroup`, etc.

Of course, this default value will be actual until another deafult declaration for the same parameter will occur in the text. And if the corresponded parameter doesn't specified in the key description body explicitly.

Also the default declaration can be used for arguments in the action descriptions (details read in the [XKB configuration files : "Actions description"](#actions-description). In this case the first word is the action name, for example

```c
SetMods.clearLocks = True;
```

And the last one, there is one another instruction that can be considered as the 'defaults declaration'. It is instruction which sets the `allownone` flag ("all members can be released") for radio-groups.

Remind that this flag can be specified inside any key description. But since it is whole radio-group attribute but no attribute of the radio-group member key this flag can be specified outside of any key description. For example:

```c
allownone = 10;
```

means the tenth radio-group has this flag.

## 5.7. Actions description

*Source : http://pascal.tsu.ru/en/xkb/gram-action.html*

- [Actions description in common](#actions-description-in-common)
- [Actions for the XKB state change](#actions-for-the-xkb-state-change)
    - [Modifiers change](#modifiers-change)
    - [Group number change](#group-number-change)
    - [Control flags (XKB Controls) change](#control-flags-xkb-controls-change)
    - [The ISO_Lock action](#the-iso_lock-action)
- [Actions for mouse events emulation](#actions-for-mouse-events-emulation)
    - [Cursor movement](#cursor-movement)
    - [Mouse buttons press](#mouse-buttons-press)
    - [Mouse buttons press with locking](#mouse-buttons-press-with-locking)
    - [A "defaul button" choice](#a-defaul-button-choice)
- [Other action.](#other-actions)
    - [Message sending](#message-sending)
    - [Another key press emulation](#another-key-press-emulation)
    - [X-server termination](#x-server-termination)
    - [Screens switching](#screen-switching)
    - [Pressing buttons of another device served by XKB](#pressing-buttons-of-another-device-served-by-xkb)
- ["Special" actions](#special-actions)
    - ["Empty action"](#empty-action)
    - ["Raw" action](#raw-action)
- [Defaults declaration](#defaults-declaration)

### 5.7.1. Actions description in common

Actions descriptions are used in the `xkb_symbols` type file where an `action` can be bound to scan-code and in the `xkb_compat` type file where the action can be bound to control symbols. (Remind that the `xkb_compat` file contains "interpretations" that are special tables which helps to change actions-to-keycode binding when control symbols-to-keycode binding has been changed).

In common the action description looks like the function declaration in C language:

```c
action_name '(' arguments_list ');'
```

But a difference is that arguments are not values only but name-value pairs:

```c
argument_name '=' argument_value
```

For example:

```c
MovePointer(x=10, y=10, repeat=False);
```

By the way, the `xkbcomp` program which compiles XKB configuration files in many cases understand different names for the same action and different names for the same argument.

Inside the XKB the action is some structure which contains:

- an action code (or number);
- field of flags that modifies in some way the action;
- fields that contain action arguments (it can be some of them or even none)

Of course, the number of arguments and their meanings depends on the action meaning. But flags in many actions have the same names and mean the same. And note that not all flags can be specified in the configuration file explicitly.

For example, some actions have arguments that can be either absolute values or some addition to current value. It can be cursor coordinates, symbols group number, etc. Internally for distinguish these two types of arguments an `Absolute` flag is used. But this flag can't be specified explicitly. The XKB (`xkbcomp`) guess about argument type looking at presence of `+` or `-` signs before the argument value.

It means that a

```c
SomeAction(x=10, y=10)
```

declaration means absolute values for `x` and `y` but a

```c
SomeAction(x=+10, y=+10)
```

declaration means positive additions for the same variables.

Another example of such flags are flags that defines when action must be performed - at the key press or release. Almost every action has such flags although in some cases it makes no sense (for example, would you feel any difference if the `CapsLock` modifier will be set at the corresponded key press or at its release?).

These flags can't be specified in the action description or their specification are made with some 'pseudo-argument' ('pseudo' means that this argument doesn't have any corresponded field or flag in the internal structure described the action).

(You can ask - "if such flags can't be specified why them had been designed"? The thing is that the XKB protocol has special requests to X server that allows to load or change any action from application. This requests have none limits and allows to set any flags available for the action.)

And some other word about flags specification inside action description. Although they are separate bits of one field inside internal structure (which describes the action) but in the description they are specified as separate variables of boolean type. Since they are boolean variables their values can be `true` or `false` but the xkbcomp also understands another words as boolean values. The `true` value can be written as `yes`, `on` or `true` and for the 'false' you can use words `no`, `off`, false.

But it is not all. Specially for boolean variables there is short record. You can write simply variable name (without value) and it will mean the variable have value `true`. But if you put a `!` or `~` sign before the name it means that the variable have value `false`.

For example, all next lines are completely equivalent:

```c
SomeAction(..., SomeFlag=yes, ...); 
SomeAction(..., SomeFlag=on, ...); 
SomeAction(..., SomeFlag=true, ...); 
SomeAction(..., SomeFlag, ...);
```

and all next lines are equivalent too:

```c
SomeAction(..., SomeFlag=no, ...); 
SomeAction(..., SomeFlag=off, ...); 
SomeAction(..., SomeFlag=false, ...); 
SomeAction(..., !SomeFlag, ...); 
SomeAction(..., ~SomeFlag, ...);
```

But note that every flag has some default value so in many cases it is not needed to specify these flags explicitly.

### 5.7.2. Actions for the XKB state change

I should remind that the XKB state includes [current modifiers set](#xkb-state-modifiers), [current group number](#xkb-state-current-group-number) and ["set of control flags" (XKB Controls)](#xkb-state-control-flags-xkb-controls).

And it being known that the modifiers set and the group number are distributed into three variables which value can be changed independently. Therefore there are three action for modifiers change (each action changes own variable) and three actions for the group number change.

#### 5.7.2.1. Modifiers change

As I have said above there are three variables for modifiers - `base modifiers`, `latched modifiers` and `locked modifiers`.

Corresponded actions for their change are:

- `SetMods` - changes the `base modifiers` variable,
- `LatchMods` - changes the `latched modifiers` variable,
- `LockMods` - changes the `locked modifiers` variable.

The main argument for all three actions is - `modifiers` (or shortly - `mods`). And its value must be name of virtual or real modifier. (Strictly speaking all modifiers here are virtual ones but all real modifiers have virtual 'relatives' with the same names and there are some other virtual modifiers with another names.) If one action has to change some modifiers all their names can be specified in one argument through plus sign. For example:

```c
SetMods(mods=Shift+Control);
```

Instead of modifier names a special word `UseModMapMods` (or `ModMapMods`) can be used here. It means that modifiers itself must be taken from the 'virtual modifiers' field which is part of the key description (see [Internals: modmap and vmodmap](#real-and-virtual-modifiers)).

Also it must be mentioned that these three action have some other differences besides different variables them change. They perform different tasks at keypress and key release time. Lets remember what is different in `Shift` and `CapsLock` keys action. The first one has to affect other keys while it stais pressed only. It means at moment when it is pressed the `Shift` modifier must appear ant this modifier must disappear automatically when the key will be released.

But the `CapsLock` must affect long time, at the first press of the key its modifier must become active and stays in such state even after you release the key. But after the second press/release the modifier must become unactive.

Thus first two actions are designed for modifiers like `Shift`. It means when key with such action is pressed the modifier specified in argument will been added to corresponded variable (`base` or `latched`) but at the key release the same action preforms inverse operation - removes the modifier.

But the `LockMods` action at the first call adds only modifier and do nothing at the key release. But it the modifier is already set (it means that it is secondary press of the same key) the actions removes the modifier from the `locked modifiers` variable.

Note that it is not necessary to use `SetMods` action for the `Shift` modifier or use `LockMods` action for the `Lock` modifier. You can 'to lock' the `Shift` or contrary - make the `Lock` active while the key stay pressed. But it depends on what you really what to get. :-)

Also the behavior of two first actions can be slightly changed by two flags that are `clearLocks` and `latchToLock`.

Therefore the complete description of all details looks like

| Action | At press | At release |
| --- | --- | --- |
| `SetMods` | Adds modifiers to `base modifiers` | - Removes modifiers from base modifiers <br> - if `clearLocks=yes` and between press and release of this key no one other key has been pressed the same modifiers will be removed from `locked modifiers` too. |
| `LatchMods` | Adds modifiers to `latched modifiers` | - Removes modifiers from `latched modifiers`<br>- if `clearLocks=yes` and between press and release of this key no one other key has been pressed the same modifiers will be removed from `locked modifiers` too.<br>- `if latchToLock=yes` the same modifiers will be stored in `locked modifiers` |
| `LockMods` | - Adds modifiers to `base modifiers`,<br>- if these modifiers are absent in `locked modifiers` adds them there and removes them from `locked modifiers` otherwise. | - Removes modifiers from `base modifiers`,<br>- `locked modifiers` stay unchanged. |

#### 5.7.2.2. Group number change

Like the modifiers set the group number is distributed to three variables - a `base group`, a `latched group` and a `locked group`. The real or effective group number is sum of these three variables. If the sum result (it can be negative too) is out of bounds (less than first group or more than number of groups really used in keyboard map ) it will be adjusted using one of three [adjusting methods](#keeping-in-range-methods-for-group-number). By the way, the value of each variable also must be adjusted with the same method at every time the value is changed.

Actions for group number change are similar to actions for modifier set change:

- `SetGroup` - changes the `base group`
- `LatchGroup` - changes the `latched group`
- `LockGroup` - changes the `locked group`

Of course, the argument of such actions is not the modifiers set but group number (or simply `group`). But the main difference from 'modifiers actions' is that group number can be either absolute value or increment to current value of corresponded variable (increment can be negative).

As I told abowe, to make xkbcomp understand that you mean the increment but not the absolute value the argument must be specified with '+' or '-' sign. For example:

- `LockGroup(group=1)` means - write to the `locked group one;`
- `LockGroup(group=+1)` means - increase the `locked group` value by one;
- `LockGroup(group=-1)` means - decrease the `locked group` value by one.

And like 'modifiers actions' these actions have difference in acts they perform at key press and release. The `SetGroup` action and the `LatchGroup` action at the press puts needed value into own variable but cleans the variable at the key release.

By the way, note that group number varies from 1 to 4 and never is zero. So everywhere I say the variable is 'cleaned' it means set the value 'first group'.

The `LockGroup` action behavior is slightly differ from the `LockMods` behavior. It only puts (or increases) needed value to the `locked group` at the key press and never cleans this variable. Therefore if you need that sequential presses of keys with the `LockGroup` action switches all group, always use increments but not the absolute values

I should remind that after increase or decrease of the `locked group` variable its value will be corrected to fit available values range. So if your keyboard map consists of two groups and the current value of the `locked group` is 'group 2' after increasing by one this value become illegal (out of range) and the XKB will turn it back to the 'group 1' value. And if the current value is 'group 1' the addition of 1 will make the 'group 2' value without any additional tricks. Thus the action

```c
LockGroup(group=+1);
```

will switch groups successfully (the first to the second and vice versa) in any state.

First two actions can have `clearLocks` and `latchToLock` flags (like `{Set,Latch}Mods` have them).

The complete description of these actions:

| Action | At press | At release |
| --- | --- | --- |
| `SetGroup` | puts the argument value or adds the increment to the `base group` variable | - subtracts the increment or the absolute value from the `base group` variable<br>- if `clearLocks=yes` and between press and release of this key no one other keys has been pressed the action cleans the `locked group` variable. |
| `LatchGroup` | puts the argument value or adds the increment to the `latched group` variable | - subtracts the increment or the absolute value from the `latched group` variable<br>- if `clearLocks=yes` and between the press and release of this key no one other key has been pressed the action cleans the `locked group` variable.<br>- if `latchToLock=yes` the action **adds** to the `locked group` the same value that is subtracted from the `latched group` variable. |
| `LockGroup` | puts the argument value or adds the increment to the `locked group` variable | nothing changes |

#### 5.7.2.3. Control flags (XKB Controls) change

The control flags set in difference from the modifiers set or the group numer represented by one variable only.

Therefore for this set changes there are only two actions - `SetControls` and `LockControls`. Both these actions works with the same variable but (as you can guess looking at their names) the first action sets flags at the key press and removes the flags at the key release and the second one only sets flags at the first press of key and removes these flags at the second press of the same key.

The argument for both actions is named controls or ctrls.

If you want to change more than one flag they can be concatenated by '+' sign.

These actions have not any flags.

`Control flags` that can be changed by these actions are:

- `RepeatKeys`, or `Repeat`, or `AutoRepeat` - switch on/off autorepeat for all keys (it is switched on by default)
- `AccessXKeys` - switch on/off a '[AccessX](#accessx---additional-services-for-physically-impaired-persons) magic sequences' recognizing (key sequences that switches on/off other AccessX modes).
- `SlowKeys` - switch on/off SlowKeys mode
- `BounceKeys` - switch on/off BounceKeys mode
- `StickyKeys` - switch on/off StickyKeys mode
- `AccessXTimeout` - automatic deactivation of AccessX modes after timeout.
- `AccessXFeedback` - 'additional sound indication' for AccessX modes.
- `MouseKeys` - switch on/off [mouse events emulation](#mouse-emulation)
- `MouseKeysAccel` - accelerated mouse cursor movement (makes sense when MouseKeys mode is active).
- `Overlay1` - switch on/off the first [overlay group](#overlay-group)
- `Overlay2` - switch on/off the second [overlay group](#overlay-group)
- `AudibleBell` - switch on/off 'beeper' (is 'on' by default). Remind that the XKB can send special [sound events](#bell-features-extension) instead of ordinary 'cheep'. If these events are used (it means that there is some application running which uses such events) it makes sense to switch off the 'cheeper'.
- `IgnoreGroupLock` - partial control for 'state' field in key event message in the GrabKey mode. If this flag is set the locked group value will not be included to event message.
- `all` - to set all flags
- `none` - none of control flags

#### 5.7.2.4. ISO_Lock action

Its name is `ISOLock`.

This action is additional one for described above actions. It changes behavior of other actions making them 'lockable'.

It means you can press `ISO_Lock` and keeping it pressed press some of key with actions such as `SetMods`, `SetGroup`, `SetControls` or `PointerButton` (about this action see [below]()) so their behavior becomes the same as `LockMods`, `LockGroup`, `LockControls` or `LockPointerButton` respectively.

The main argument is `affect`. It allows to filter actions must be changed. Possible values are:

- `modifiers` or `mods` - change only `{Set,Latch}Mods` to `LockMods`.
- `groups` or `group` - change only `{Set,Latch}Group` to `LockGroup`.
- `controls` or `ctrls` - change only `SetControls` to `LockControls`.
- `pointers` or `ptr` - change only `PointerButton` to `LockPointerButton`.
- `all` - change all mentioned actions.
- `none` - none.

Of course, you can specify as value any combination of these words (separated by `+` sign). By default `affect=all`.

Also this key (key with this action) can be used alone. In such usage it can change the group or modifiers but in some unusual way. Its effect depends on does any other key have been pressed between its press and release moments.

If it is used for group change ...

- first of all it must have `group` argument
- at the key press the action puts the argument value into `base group`
- but at the key release the work it do can be different
    - if after its press you have pressed some other keys (letters, for example) at the key release the group number will be simply removed from `base group`. Thus the group change will be the same as the `SetGroup` do.
    - but if none other key you have pressed (only have pressed and released the `ISOLock` key) the argument value will be moved to the `locked group`. In this case the action works like the `LockGroup`.

Similar acts will be done when this key is used for any modifiers change:

- the argument `modifiers` (or `mods`) must be specified;
- at the key press these modifiers will be added to `base modifiers`;
- at the key release ...
    - if some other keys have been pressed these modifiers will be removed from `base modifiers` as at the `SetMods` action performing;
    - if none other keys have been pressed the modifiers will be removed from `base modifiers` too but will be added to the `locked modifiers` as at the `LockMods` performing.

In summary: possible arguments are `affect`, `group`, `modifiers` (`mods`).

At that the `group` and `modifiers` arguments are alternative. Without any arguments this action is the same as

```c
ISOLock(modifiers=Lock, affect=all);
```

There are not any additional flags (strictly speaking there are flags but their values is implicitly defined by mentioned above arguments).

### 5.7.3. Actions for mouse events emulation

#### 5.7.3.1. Cursor movement

The action name is `MovePtr` or `MovePointer`.

Arguments are : `x` and `y` coordinates.

It is one of actions where arguments can mean absolute values or increments to current value. I should remind that for relative values you should specify `+` or `-` sign before the argument value. Note that

```c
MovePtr(x=+10, y=0);
```

means - increase the `x` coordinate by 10 points but the `y` set to zero exactly (i.e. move cursor to the upper row of pixels).

But to specify you want to move pointer 10 points right but don't change the y coordinate you need to write

```c
MovePtr(x=+10, y=+0);
```

(in reality you can omit argument if you don't want action to change it).

This action has only one flag - `accel` (other names are `accelerate` or `repeat`). To understand what it means we need to remember that there are two modes of the cursor movement - ordinary and accelerated ones.

This flag allows to switch off the acceleration at this action performing but not vice versa. It means that at the current time the movement mode is not accelerated one this flag value changes nothing. But only when accelerated mode is switched on this flag allows to perform movement without acceleration.

Since the name of argument means 'allow acceleration' its value by default is `yes`. And you need to specify it explicitly only when you want a no value.

#### 5.7.3.2. Mouse buttons press

This action has name `PtrBtn` or `PointerButton`.

Arguments are : the button number - `button` - and the repeat counter - `count`.

The button number can be specified as an integer number (1-5) or as a 'button name' - `button1`, `button2` ... `button5`.

The repeat counter is optional and is needed if you want to make 'double click' (or triple, quadruple, etc.) by one key press. The `count` value must be positive integer.

Also instead of button number you can specify a `default` word.

Remind that in the XKB there is term such as 'default button' which values can be changed by another action. But here (in this action arguments) it can be specified that the button must be pressed is one which number is saved as 'default button'.

There are not flags for this action.

#### 5.7.3.3. Mouse buttons press with locking

The name is : `LockPtrBtn`, or `LockPointerButton`, or `LockPtrButton`, or `LockPointerBtn`.

This action is some different from previous one.

Of course you know, for some operation with the mouse (for example, the text selection) you need to press the mouse button and keeping it pressed move the mouse to another position. At the mouse emulation by keyboard it means you need to press a key (or even keys combination) that emulates the mouse button and keeping it (or them) pressed manipulate with some other keys that emulate the mouse movement. It can be very unhandy especially when for emulation not single keys but keys combinations are used (for example, Shift+'arrow').

Therefore in the XKB some actions are designed which allow to press buttons 'with locking'. It means that unlike previous action which at the key press emulates the button press but at the key release emulates the button release, this action works like `CapsLock` or `NumLock` keys.

I.e. the first press of key emulates only press of button and leave it pressed and the second press of key generates the 'mouse button is released' event.

(Actually inside the XKB this action and previous one have the same 'action code' and their different behavior is controlled by one of flags).

Arguments in general are the same as for previous action - `button` and `count`. (Although I can't imagine what the count can mean here). And like in previous case the `button` can refer to the `default button`.

But this action has one additional argument (optional) - `affect`. Using it you can specify that the action will only press the button or contrary only release it. It means you can place bind the press and release of button to different keys (of course actions on the keys must have different `affect` value).

The value of the `affect` argument can be one of :

- `lock` - only to press and lock the key (all next press will not release the button);
- `unlock` - only to release the button (if it is not pressed the action can't press it);
- `both` - the first press of key presses and locks the button and the second press of the same key releases the button. It is a default mode.
- `neither` - don't press and don't release the button. (Funny. Of course the action with such `affect` doesn't make sense.)

#### 5.7.3.4. A "default button" choice

The action name is: `SetPtrDflt` or `SetPointerDefault`.

The main argument is: the button number - `button`.

This action remembers what button in the current time is the 'default button' (remind that actions for pressing the button can refer to this button).

Note that this action allow specify either absolute button number or relative change of button number. In the last case the button number must be some integer value with `+` or `-` sign.

It is clear that if the button number after increasing on decreasing come out of available values the XKB will return it to available range. Thus you can using one key to choose the button in cycle making each one the `default button` by turns.

The action can have the additional argument - `affect`.

But for it only one value available (but this value has many names - `Button`, `DefaultButton`, `DfltBtn`) and namely this value is the default one. Therefore you never need to specify it although you can meet it in some existent files.

### 5.7.4. Other actions

#### 5.7.4.1. Message sending

The XKB allow to generate own special events instead of (or together with) usual key press/release event.

A program that want to receive such events has to request them from the server by special request sending. Note that usual key events are delivered to 'focused windows' (to applications that have requested key events for this window) but the special XKB events will be delivered to any application which have requested them regardless of what window is currently focused.

Such event message besides usual event attributes (such as the event type, Display, time, etc.) includes 6 bytes of arbitrary data which are specified in the action description and can be interpreted by the application that has received the event.

The action itself has name : `ActionMessage`, or `MessageAction`, or simply `Message`.

The main argument is : arbitrary data for the message - `data`.

You can specify it in two ways. If these six (or less) bytes can be represented as string of printable symbols they can be specified in string form. For example:

```c
Message(data="Hello!");
```

But if it is some binary data you can specify the value of each element of the `data` array separately as numeric value. For example :

```c
Message(data[0]=123, data[0]=0, data[0]=200, data[0]=255, ...);
```

Two additional arguments are report and a logical flag `genkeyevent` (its another name is `generatekeyevent`).

The `report` argument defines at what moment the message must be sent - at the key press or release. It can have values:

- `press` (or `keypress`) - the message must be sent at the key press moment;
- `release` (or `keyrelease`) - the message must be sent at the key release moment;
- `all` - to send message in both moments. Note that the `data` in both cases will be the same but the message event structure has field which points what has happened with key when the message has been sent (the key press or release).
- `none` - never send the message.

By default the `report` value is `none` (it means you need to specify its value explicitly if you want the message will really be delivered).

The `genkeyevent` flag defines - has this key to generate the ordinary key event too. It is clear that with `genkeyevent=yes` the normal key event will be sent besides the `message` event and in contrary case the `message` event only will be sent. By default `genkeyevent=no`.

#### 5.7.4.2. Another key press emulation

This action allow to emulate a pressing of key with another scan-code (`keycode`). It can be useful for 'reduced' keyboard that have not all needed physical keys.

The same problem can be solved using [overlay groups](#overlay-group). So these two mechanisms are similar and partially duplicates each other functionality.

Significant difference of this method (using action) is that besides the `keycode` itself you can specify the set of modifiers that will be included into the key event message instead of the current modifiers set.

And the second difference is that the overlay group method 'redirects' the whole keycode but the action always is placed in some cell in the 'actions table' bound to the keycode. So using the actions method you will redirect only one cell of the real key table to the one cell of the emulated key table.

The action name is : `Redirect` or `RedirectKey`.

The main argument is : `keycode` (its other names are `key` or `kc`).

Its value must be a name (not a numeric code!) of `keycode` as it defined in `xkb_keycodes` type file.

Two other arguments serves for specifying the set of modifiers. Their names are `clearmodifiers` (or `clearmods`) and modifiers (or `mods`). As you can guess, the first one describes modifiers that must be cleaned from the current modifiers set and the second one describes modifiers must be added. Of course, both arguments are optional and if no one of them is specified the current modifiers set will be reported in the emulated key event.

The value of such arguments is the same as in actions for changing the modifiers set. It means it consists of real and/or virtual modifiers names separated by '+' sign.

#### 5.7.4.3. X-server termination

The action name is : `Terminate` or `TerminateServer`.

The result of this action is the same as after pressing of a 'magic combination' `Control+Alt+BackSpace`.

That action has not any arguments or flags.

I'd like to note that the `Control+Alt+BackSpace` combination is processed before the XKB module and have no relation to the XKB actions. Therefore you can't cancel it in the XKB configuration but only add another one combination with the same effect.

#### 5.7.4.4. Screen switching

This action isn't implemented in the XFree86. It means you can to bind it to some key but will not get any effect.

By idea it has to switch single screens of the X-server or switch between X-server and console terminals.

The action name is : `SwitchScreen`.

The argument is : `screen`. Its value must be integer number.

This is another one case where the argument can mean absolute value or relative increment.

In the last case there must be `+` or `-` sign before value specified.

This action has one flag named `Same` (or `SameServer`).

If the flag value is `true` it implies switching of X-server screens (it means 'the same server'). Otherwise this action has to switch to some console terminal.

#### 5.7.4.5. Pressing buttons of another device served by XKB

Except a mouse events the XKB can emulate events of other input devices (`joystick` for example). For such device buttons emulation there are two actions like `PointerButton` and `LockPointerButton`.

The first action name is `DevBtn`, or `DeviceBtn`, or `DevButton`, or `DeviceButton`.

The second one name is `LockDevBtn`, or `LockDeviceBtn`, or `LockDevButton`, or `LockDeviceButton`.

Like mouse's actions these actions have arguments - `button` and `count`. But they have one another mandatory argument - `dev` (or `device`) that means the device number.

### 5.7.5. "Special" actions

#### 5.7.5.1. "Empty action"

In some cases there can be some empty cells in the actions table. For example, a type of key implies two shift levels but you really need an action in only one of cells. To fill empty cells there is special 'empty action' - `NoAction()`.

#### 5.7.5.2. "Raw" action

Remind that we talk about how actions are described in the text files which then will be compiled by the xkbcomp program. Compiled actions are processed inside X-server by the XKB module.

It is possible that the server can perform some actions but the xkbcomp doesn't know them yet. (I should mention that there are not such action in XFree86).

For such case the xkbcomp offers possibility to describe complete internal structure (that describes action) as numeric codes.

For this purpose there is special action - `Private`.

Also remind that any actions inside the server represented by some structure that contains fields such as code, flags ans some arguments fields.

All these fields are bytes. There are 6 bytes allocated for all arguments. If some arguments has bigger size it simply occupies some bytes.

Therefore the `Private` action arguments are:

- `type` - the action code (or number)
- `data` - byte array that contains flags and all arguments.

Values for the `data` can be specified in the same way as for the `Message` action.

I.e. it can be string of printable symbols (although in this case it is rather useless)

```c
Private(type=123, data="abcde");
```

or you can assign numeric value to each element of the `data` array

```c
Private(type=123, data[1]=0, data[2]=100, data[3]=12);
```

### 5.7.6. Defaults declaration

In files where actions descriptions can appear (`xkb_compat` and `xkb_symbols`) also instructions such as 'defaults declaration' can be used.

They looks like assignment some values to fields of structure in C language. It means that the left side is combination of two words separated by period sign.

These declarations can be used for specifying actions flags values by default. In this case the first word (in the left side of assignment) is an action name and the second one is a flag name. Of course the value in the right side can be `True` or `False` only.

For example :

```c
setMods.clearLock = True;
```

means that in all next `SetMods` action description the `clearlock` flag must be added implicitly. And

```c
latchMods.clearLock = True; latchMods.latchToLock = True;
```

means that in all `LatchMods` actions `clearLock` and `latchToLock` are implied.

# 6. Examples of modifying the XKB configuration

*Source : http://pascal.tsu.ru/other/xkb/examples.html + automatic translation by Copilot*

First of all, I want to note that none of the solutions considered in the examples claim to be "correct".

Moreover, I myself consider many of them either excessively "clumsy" (cumbersome), or "ideologically incorrect".

But, on the other hand, I am not offering ready-made solutions to all problems, I only want to show - what can be achieved by simply modifying the XKB text "configs".

First, let's settle the question...

## 6.1. Where shall we experiment ?

Of course, all configuration changes can be made directly in the corresponding XKB configuration files. But this is very inconvenient for several reasons

- you always want to be able to "roll back" to the standard configuration, so you will have to save the original files separately;
- if these files change in subsequent versions of "`X`", you will have to either transfer your changes manually, or continue using the old files;
- and, finally, if we are making changes to only one or two definitions, why should we search for them every time in a "multi-story" text.

At the same time, `xkbcomp` makes it easy to "string together" several files when describing a single XKB configuration component. For example, the file (block) describing the `xkb_types` component may look like

```c
xkb_types { include "basic+pc+my_types+another_useful_type"; };
```

Which means :

- take the description from the `basic` file;
- add to it the description from the `pc` file;
- add the description from the `my_types` file;
- and, finally, add another description from the `another_useful_type` file.

In this case, if the file being added contains a definition for some element already described in the previous files, the new definition usually replaces the old one, without affecting all the other definitions.

So. Let's put all changes/corrections/additions in separate files and simply "add" these files to the existing ones.

Although, in some cases (especially when adding to `xkb_symbols`), it may be more effective not to "add", but to declare the added file with a separate instruction - `replace`.

Let me remind you that the "plus sign" in the `include` instruction means that the instructions from the file will be added in override mode (see ["Merge mode"](#merge-mode).). And when redefining keys, the replace method is often required.

Therefore, when adding to `xkb_symbols`, instead of one long `include` it is better to use a construction like :

```c
xkb_symbols { include "en_US(pc104)" replace "my.symbols" replace "one_another_symbol" };
```

Now all that remains is to decide - where to "add" them ?

First, let me remind you that the `xkbcomp` program can change the XKB settings "on the fly" directly in a running X server. To do this, its second argument ("where to") must specify the "X display". If you are working on the same machine where the X server is running, it looks like

```sh
xkbcomp ... :0.0
```

(it can be even simpler - ":0")

But the first argument must be a file describing one or more configuration components. In order to load all the necessary configuration components with a single command, let's first create a file with a complete description of all the components, corresponding to your current configuration.

This is not difficult at all, but it depends on which method of specifying the complete configuration is used in your XF86Config (see ["How to configure XKB"](#how-to-configure-xkb))

(I hope that you use one of the methods "in its pure form", and not a "mishmash" of all possible instructions).

## 6.2. "First method"

If you use the first method - listing the necessary components (`keycodes`, `types`, `compat`, `symbols`, `geometry`).

Simply copy all instructions of the `Xkb****` type from the "Keyboard" section of the XF86Config file into our file. And adjust them slightly.

For example, you have written there :

```c
XkbKeycodes "xfree86" XkbTypes "default" XkbCompat "default" XkbSymbols "us(pc104)+ru" XkbGeometry "pc(pc104)"
```

You need to :

- replace the `Xkb` prefix with `Xkb_` in all lines (it is not necessary to change the "case" of the letters),
- insert the `include` instruction into each line,
- enclose the resulting `include "..."` instructions in curly braces and end them with `;`,
- and, finally, add the "wrapper" - `xkb_keymap { .... };` .

The result should be :

```c
xkb_keymap { Xkb_Keycodes { include "xfree86" }; 
             Xkb_Types { include "default" }; 
             Xkb_Compat { include "default" }; 
             Xkb_Symbols { include "us(pc104)+ru" }; 
             Xkb_Geometry { include "pc(pc104)" }; 
};
```

This is the complete description of the XKB configuration. Which can be loaded into the X server by the xkbcomp program.

We can "add" all our additions to the corresponding lines of this description.

## 6.3. "Second method"

If you use the second method - specifying a complete `keymap`. In this case you simply need to find the specific `keymap` and copy it into our file.

For example, your XGF86Config contains only the line

```c
XkbKeymap "xfree86(ru)"
```

It indicates that the complete description is located in the file `{XKBROOT}/keymap/xfree86`, in the "ru" block.

Find this file. Find the block in it

```c
xkb_keymap "ru" { .... };
```

And "cut" it out of there. (Since our file contains only one block, the block name can be removed).

No further corrections are required.

## 6.4. "Third method"

If you use the third method - by specifying `rules`, `model`, `layout`.

In this case everything is a little more complicated, since `xkbcomp` itself does not understand this method.

However, in this case you can "manually" perform the conversion of rules/model/layout into configuration components (`keycodes`, `symbols`, etc.).

For example, your configuration file says

```c
XkbRules "xfree86" XkbModel "pc104" XkbLayout "ru" XkbOptions "grp:shift_toggle"
```

First you need to find the "rules" file. This will be the file `{XKBROOT}/rules/xfree86`.

In the first section, which follows the "template"

```c
! model = keycodes geometry
```

using your model - "pc104", find the names of the files (blocks) for xkb_keycodes and `xkb_geometry`. Most likely these will be :

```c
xkb_keycodes - "xfree86" xkb_geometry - "pc(104)"
```

Now, in the second section, after the "template"

```text
! model layout = symbols
```

we will find the appropriate file for `xkb_symbols` using the "model" - "pc104" and the "layout" - "ru".

Most likely, the "ru" layout is not mentioned there. But there is a rule

```c
pc104 * = en_US(pc104)+%l%(v)
```

where `%l` must be "replaced" with the name of the "layout", and `%(v)` - with the name of the "variant".

Since no "variant" is specified, this rule will "expand" into

```c
xkb_symbols - "en_US(pc104)+ru"
```

The next section, after the "template"

```c
! model layout = compat types
```

is actually very simple

```c
* * = complete complete
```

That is, regardless of the specific values of `model` and `layout`, both `xkb_compat` and `xkb_types` must be taken from the "complete" files.

Thus, for our complete configuration file, the values are :

```c
xkb_types - "complete" xkb_compat - "complete"
```

And, finally, the last section, after the "template" :

```c
! option = symbols
```

indicates that for our "option" - `grp:shift_toggle`, the "group(shift_toggle)" block must also be "added" to the already selected file for `xkb_symbols`.

Now do not forget to add the words `include`, the braces in the right places and the "wrapper" `xkb_keymap { ... };`.

The result should be :

```c
xkb_keymap { xkb_keycodes { include "xfree86" };
             xkb_types { include "complete" }; 
             xkb_compat { include "complete" }; xkb_symbols { include "us(pc104)+ru+group(shift_toggle)" }; 
             xkb_geometry { include "pc(pc104)" }; 
};
```

This is our working "complete configuration", to which we can write "additions" - corrections/additions.

Finally, it should be noted that you can do all this (both the complete description and the additional files) in a separate directory, since when "parsing" include, `xkbcomp` first looks for files in the current directory, and only then in the "standard" location - `{XROOT}/lib/X11/xkb`. Naturally, it is assumed that during our experiments we run `xkbcomp` while in this directory.

And later, if you decide that "this is good", you can distribute the files with corrections into the corresponding subdirectories (`keycodes`, `types`, `symbols`, etc.) of the XKB "home directory" - `{XROOT}/lib/X11/xkb`. And adjust the X server configuration file so that it loads your configuration at startup.

So. Examples of modifying the XKB configuration :

- [Example 1 - A new type for the Enter key](#example-1---a-new-type-for-the-enter-key)
- [Example 2 - Adding a new "old" keyboard layout](#example-2---adding-a-new-old-keyboard-layout)
- [Example 3 - "Variations on the theme" of "Russian/Latin" switches (and once again "Russian")](#example-3---variations-on-a-theme---russianlatin-switches-and-once-again-russian)
- [Example 4 - A few more "switches"](#example-4---a-few-more-switches)

## 6.5. Example 1 - A new type for the Enter key

*Source : http://pascal.tsu.ru/other/xkb/example1.html + automatic translation by Copilot*

Let's consider an example - why a new type might be needed. And what needs to be done.

So. The problem...

"By default" the `Enter` key belongs to the `ONE_LEVEL` type, that means it always produces the same code (`CR`) with any modifiers.

But I am used to the fact that in "console mode" this same key, pressed together with `Control`, changes its value to `LF` (at least, that is how it works in FreeBSD).

In order for it to behave the same way in XKB, we can define a new type (let's create a file `my.types` for this and not forget to "add" it to the line specifying the files for `xkb_types`).

```c
type "CTRL_DEPEND" { modifiers = Control; 
                     map[None] = Level1; 
                     map[Control] = Level2; 
                     level_name[level1] = "Base"; 
                     level_name[level2] = "Control"; 
};
```

(Actually, level names - `level_name` are not needed for XKB to work, but the X server really does not like "incomplete" definitions.)

Accordingly, in the `xkb_symbols` description we need to change the definition for the `Enter` key (this is scan code `<RTRN>`).

Let's create a file `my.symbols` (do not forget to "add" it where necessary) and put our new definition in it.

The "classic" definition for `<RTRN>` (it can be found, for example, in the file symbols/us) looks like :

```c
key <RTRN> { [Return] };
```

We need to specify that this key has the type `CTRL_DEPEND`, and add a value for the newly introduced second "level" - `Linefeed` .

```c
key <RTRN> { type="CTRL_DEPEND", [ Return, Linefeed ] };
```

All that remains is to reload the configuration with the `xkbcomp` command. And make sure that everything works.

It should be noted that applications already running (for example - `xterm`) will not notice these changes, since all type descriptions are used by the Xlib library and are loaded when the application starts. Therefore, running applications will not notice that a new type has appeared.

But everything launched after reloading the configuration should notice the changes.

And now it is time to say that for this task, a new type is not required.

( I did warn you that my examples are not a "good" or "correct" solution :-).

Usually, the loaded "configs" already contain a suitable type - `PC_BREAK`. It is used only for the `Break` key, but nothing prevents us from "assigning" it to the `Enter` key as well.

Therefore, it is sufficient to create only a new definition for scan code `<RTRN>`.

```c
key <RTRN> { type="PC_BREAK", [ Return, Linefeed ] };
```

## 6.6. Example 2 - Adding a new "old" keyboard layout

*Source : http://pascal.tsu.ru/other/xkb/example2.html + automatic translation by Copilot*

Let's consider - how to add another group with a different keyboard layout.

Why might this be needed ?

Well, for example, the problem (described in ["Why doesn't Russification work?"](#why-doesnt-russification-through-xkb-work-) - you have programs, statically linked "binaries", which flatly refuse to understand codes of the `Cyrillic_*` type. You can make a layout especially for them, in which there will be not two-byte codes for Russian letters, but single-byte `KOI8-R` codes.

Perhaps you will want to add a layout in `cp1251` encoding or some other one, which differs from the standard in the arrangement of Russian letters.

(It should be noted that this approach (adding a new encoding for Russian letters using an additional group) - is, generally speaking, a bad solution. Especially if you do not use a new locale. The correct approach would be - to add the corresponding recoding table to Xlib and create a suitable "`X`" locale.
But, as I have already said, I am not offering correct solutions :-), only giving examples - how this can be done.)

So, in this example let's concentrate on the task - adding a "single-byte `koi8-r` encoding" for "old" or "dumb" client programs.

First of all, it should be noted that you must already have two groups in use. The first - "Latin" - the second - "Cyrillic" - with the "correct" codes for Russian letters (`Cyrillic_*`).

The new group must be added not "at the end" (as the third), but "in the middle" - so that it becomes the second - and the "correct" Cyrillic becomes the third.

Why ? Because "traditional" programs (with the old Xlib) understand only the first and second groups. Moreover, they select the second when the modifier corresponding to the `Mode_switch` symbol is set. Well, the XKB compatibility "table" will take care of setting the modifier. If yours is standard, the corresponding modifier will be set for all groups except the first (that is, in our case both for the "old" encoding and for the "new" one).

But "old" programs will always look for symbols only in the second group (they do not even suspect the existence of the others). And "new" programs, compatible with XKB, will find their layout anyway, whether it is in the second, third, or even fourth group.

One more remark. Naturally, we will add new symbols in `xkb_symbols`. In doing so, it would be logical not to write it "from scratch", but to take the existing `symbols/ru` file as a basis and extend it. If we "add" our file to the corresponding `xkb_symbols` description, we will have two files describing the same keys, with the second completely rewriting the first.

Therefore, it is logical to remove the "standard" file "ru" from the description altogether, and leave only our own.

That is, the corresponding line in our "complete configuration description" will look not like :

```c
xkb_symbols { include "en_US(105)+ru+new-ru" };
```

but a little shorter :

```c
xkb_symbols { include "en_US(105)+new-ru" };
```

So. We take the `symbols/ru` file into our directory and start "mangling" it.

It should be noted that, most likely, you will find three blocks in it :

```c
xkb_symbols "toggle" {...}; 
xkb_symbols "shift_toggle" {...}; 
xkb_symbols "basic" {...};
```

Moreover, only the third actually describes the arrangement of Russian letters, while the first two simply add two different ways of switching "Russian/Latin".

Usually, if your complete configuration specifies just the ru file, the first block is loaded. And the `CapsLock` key becomes the "Russian/Latin" switch.

First, for our task this is very bad (the way the symbols for this key are described). But we will talk about that a little later.

For now I suggest simply throwing out ("cleaning out") the first two blocks and leaving only the `basic` block. And we will add the switch later directly to the `basic` block, or "add" a suitable block from the `symbols/group` file (it describes no fewer than six different ways of switching).

So. We have thrown out the first two blocks and begun correcting/extending the "basic" block.

For each key whose description contains `Cyrillic` symbols, we need to insert in the middle (as the second group) another group with single-byte symbols in `koi8` encoding. Let me remind you that symbols can be specified not only by symbolic names (such as `Cyrillic_*`), but simply by a numeric code. For example, the key :

```c
key <AB01> { [ z, Z ], [ Cyrillic_ya, Cyrillic_YA ] };
```

we must describe as :

```c
key <AB01> { [ z, Z ], [ 0xd1, 0xf1 ], [ Cyrillic_ya, Cyrillic_YA ] };
```

Naturally, the first code corresponds to the lowercase letter, and the second - to the uppercase one.

How do we choose the codes ? Well, first, from the names of the letters you can guess - which Russian letter they mean and, if you have a table at hand showing which `koi8-r` code corresponds to which Russian letter, simply copy it from there.

And second, I can tell you that the low byte of a `Cyrillic` code actually corresponds to the `koi8` code of that letter, while the high byte is always six.

Therefore, you can take the file in which the numeric values for codes of the `Cyrillic_*` type are described - this is the file `/usr/X11R6/include/X11/keysymdef.h`. And copy the corresponding codes from there, discarding the leading six.

Those who are especially lazy can take a ready-made file [ru-koi-3gr](./ru-koi-3gr).

So, we have created a new keyboard description file, which now has three groups. We must not forget about the switch between groups.

First, it should be noted that all switch variants use a special symbol for their purposes - `ISO_Next_Group`, and its semantics, described in `xkb_compat`, are such that it simply cycles through all possible groups. That is, when a key (or key combination) with this symbol is pressed, the current group value simply increases by one, and when the counter reaches the last group, it simply returns to the first (see ["Internals":""Keeping in range" methods for group number"](#keeping-in-range-methods-for-group-number)).

Thus, with the same "Russian/Latin" switch we can cycle through all three groups in succession.

You can choose your favorite switching method from the `symbols/group` file and "add" it to the `xkb_symbols` description, for example,

```c
xkb_symbols { include "en_US(105)+new_ru+group(shift_toggle)" };
```

Just one remark about switching with the `CapsLock` key.

The thing is that traditionally the `Caps_Lock` symbol is also "attached" to this same key, so that it can perform its main function as well (when pressed with Shift).

The problem is that the real `Lock` modifier is associated with this symbol. In the end, however, XKB binds real modifiers not to the symbol, but to the scan code of the key. Therefore, when this key is pressed, the "modifier state" will contain not only the modifier indicating that an alternative group has been selected, but also the real `Lock` modifier (although you are pressing the key as `ISO_Next_Group`, not as `Caps_Lock`).

As a result, the client program will see that you have not only selected an alternative group, but have also "firmly" held down `Shift` (although `Shift` should cancel the effect of Lock, but... for some reason it does not work). Naturally, in this case, whether you press `Shift` or not, you will always get only lowercase (or only uppercase) letters.

To prevent this, the real `Lock` modifier should be "detached" from this key. Unfortunately, the "binding" of the modifier to the `Caps_Lock` symbol is "buried" deep in the files that are "included" in `en_US`. And it is no longer possible to cancel this assignment in additional files.

Therefore, so as not to "dig through" all the files implicitly included in our complete configuration, it is better simply to remove the `Caps_Lock` symbol from the description of the `<CAPS>` key.

If you are sorry to lose this function - "attach" it to some other key. And if you use another method for switching "Russian/Latin" - you will not have the described problem at all.

So. If your favorite switching method is the `CapsLock` key, then the last thing we need to do is not to "add" this method from the `symbols/group` file (where this key has the Caps_Lock code), but simply to write a definition for the `<CAPS>` key into our new layout :

```c
key <CAPS> { [ISO_Next_Group] };
```

Now we can reload the configuration with the `xkbcomp` program and look at the result.

By the way, it is amusing that "old" programs now work both when the second group is enabled and when the third is enabled. Because in both cases they see in the "modifier state" the modifier indicating that an alternative group is enabled, and they always take the symbol codes from the second group. That is, for them there is no noticeable difference between the two XKB states (second or third group enabled).

Interestingly, some "new" programs, for example - xterm, also work correctly with both groups. Because... who the hell knows - why :-)

The only inconvenience - complicated group switching (especially if you do not use any group-switching indicators). It is very unusual when the "Russian/Latin" switch suddenly acquires not two, but three states.

And how to make switching between three (and more) groups more pleasant, we will consider in the next example.

## 6.7. Example 3 - "Variations on a theme" - "Russian/Latin" switches (and once again "Russian")

*Source : http://pascal.tsu.ru/other/xkb/example3.html + automatic translation by Copilot"*

- [First method - simple and inconvenient](#first-method---simple-and-inconvenient)
- [Second method (using a modifier)](#second-method-using-a-modifier)
- [Third method (using an additional group-number variable)](#third-method-using-an-additional-group-number-variable)
- ["Final chord" - "detaching" from scan codes](#final-chord---detaching-from-scan-codes)

Suppose you have completed the previous example or obtained (created) a keyboard layout with three groups from somewhere else.

And you do not like the method of switching between groups - three positions on one "Latin/Russian/Russian" switch.

**What can be done ?**

Well, first of all, let's forget about the `ISO_Next_Group` symbol for now, to which such an inconvenient "action" is "attached". (Actually, the semantics of `ISO_Next_Group` can also be changed, but let's postpone that question for now).

For simplicity, we will assume that switching is done with a single key (usually - `CapsLock`), rather than a key combination (such as - `Shift+Shift` or `Alt+Shift`).

Let me remind you that `actions` can be specified directly in the key description, and different ones for different groups.

By the way. Let me remind you that, first, we will make most changes in a file of type `xkb_symbols`. And second, since these changes do not simply extend existing key definitions, but change them radically, it is best to add them to the "overall configuration" not by "adding" them with a plus sign, but with a separate replace instruction, for example -

```c
xkb_symbols { include "en_US(pc104)" replace "new.symbols" };
```

(Actually, the `replace` "method of adding" can be specified in the file before each instruction. But, for some reason, this does not always work.)

### 6.7.1. First method - simple and inconvenient

The most trivial method - make two switching keys, each with two states. One key switches `Latin/old Russian`, the other switches `Latin/new Russian`. Or in terms of "group number", the first key switches `group1/group2`, the other swiches `group1/group3`.

Let's choose two scan codes and "attach" "actions" to them :

```c
key <...> { actions[Group1]= [ LockGroup(group=2) ], actions[Group2]= [ LockGroup(group=1) ] }; 
key <...> { actions[Group1]= [ LockGroup(group=3) ], actions[Group3]= [ LockGroup(group=1) ] };
```

Of course, this is an incomplete description. We need to add the first key's "behavior" when group 3 is active, in case we press it when the third group has already been selected using the second switch. And, correspondingly, the "behavior" of the second key in the "group 2" state.

Besides, the description must contain not only an "actions" table but also a symbols table. In our case we can use the special "pseudo-symbol" - `NoSymbol`.

Then the complete description will look like

```c
key <...> { [NoSymbol],[NoSymbol],[NoSymbol], actions[Group1]= [ LockGroup(group=2) ], actions[Group2]= [ LockGroup(group=1) ], actions[Group3]= [ LockGroup(group=1) ] }; 
key <...> { [NoSymbol],[NoSymbol],[NoSymbol], actions[Group1]= [ LockGroup(group=3) ], actions[Group2]= [ LockGroup(group=1) ], actions[Group3]= [ LockGroup(group=1) ] };
```

But, in my opinion, this switching method is even more inconvenient. (I never promised "good" solutions :-).

Therefore, I have not even tried it and do not recommend it to you.

### 6.7.2. Second method (using a modifier)

A more convenient method, it seems to me, is one where our familiar switch (let it be `CapsLock`) continues to switch "Latin/Russian". But which particular "Russian" (the second or third group) it selects - will be determined by another key.

Naturally, each switch then has two states. The main switch - "Latin/Russian" - and the additional one - "group2/group3".

In other words, the "behavior" of the main switch must change depending on whether we have pressed the additional switch (and how many times - an even or odd number).

Actually, I already wrote these two "behaviors" in the previous example. Only there they were two different keys, and we need to combine them on one. Incidentally, you can notice that these two descriptions differ in only one line - "transition from the Group1 state", while the remaining parts of the description coincide.

So. Subtask - how can we make the "behavior" of a key change depending on the state of some other key.

The first thing that comes to mind - using some modifier. Let me remind you that each group can be divided into levels (`shift levels`), and selection of a particular level depends on the modifier state. Moreover, we can change this dependence however we like by inventing new key "types".

All we need - take some modifier (virtual), invent a "type" in which switching to the second level depends only on that modifier (so that our main switch responds only to this modifier) and, finally, divide the first group of our (main) switch into two levels and "assign" different actions to them.

Naturally, "setting/clearing" the modifier must be "attached" (using the corresponding "actions") to the second switch.

So. The description of the main switch will now have the form :

```c
key <...> { type[Group1]=".....", [NoSymbol, NoSymbol], [NoSymbol], [NoSymbol], 
            actions[Group1]= [ LockGroup(group=2), LockGroup(group=3)], 
            actions[Group2]= [ LockGroup(group=1) ], 
            actions[Group3]= [ LockGroup(group=1) ] 
};
```

(we will invent the "type" a little later).

Now we need to "invent" a modifier and a new type. And here an "ambush" awaits us. The fact is that `xkbcomp` (at least in its present state) does not allow a new virtual modifier to be declared. Only those already predefined in it can be used.

Fortunately, among its modifiers there is already a suitable one - `LevelThree`. And it is suitable because

- first, it is practically unused (at least in "Russian" configurations),
- and second, there is already a suitable type using this modifier, and we will not have to describe it.

Thus, we take the `LevelThree` modifier and the `THREE_LEVEL` type :

```c
type "THREE_LEVEL" { modifiers = Shift+LevelThree; 
                     map[None] = Level1; 
                     map[Shift] = Level2; 
                     map[LevelThree] = Level3; 
                     map[Shift+LevelThree] = Level3; 
                     level_name[Level1] = "Base"; 
                     level_name[Level2] = "Shift"; 
                     level_name[Level3] = "Level3"; 
};
```

Let me remind you that it should already be in our "complete configuration" by default. Just note that it defines not two, but three levels. Moreover, "our" modifier "sends" us to the third level. But there is nothing wrong with that. We will simply move the second "action" to the third level, while the second can be filled with a "placeholder" - `NoAction()` or made the same as the first level (note : the second level is when `Shift` is pressed).

Thus, our main switch (let's finally decide that it will be `<CAPS>`) takes the form

```c
key <CAPS> { type[Group1]="THREE_LEVEL", 
             [NoSymbol, NoSymbol, NoSymbol], [NoSymbol], [NoSymbol], 
             actions[Group1]= [ LockGroup(group=2), NoAction(), LockGroup(group=3)], 
             actions[Group2]= [ LockGroup(group=1)], 
             actions[Group3]= [ LockGroup(group=1)] 
};
```

Now we can deal with the second key, which will "raise/lower" the `LevelThree` modifier. Of course, this may be not a single key, but some key combination. But for simplicity, let's first take a separate key. On my ("Microsoft") keyboard I used the "Menu" key (scan code `<MENU>`) for this. But if you do not have such a key, you can use one of the paired keys (`Shift`, `Control`, `Alt`).

So. Let's devise the "behavior" of the `<MENU>` key.

First of all - I think you do not want to hold it down all the time while it is needed. That is, we need it to "raise" the modifier on the first press, and lower it on the second.

This is exactly what the LockMods "action" does (in the locked modifiers variable). Let me remind you that SetMods and LatchMods "hold" modifiers only while the key is pressed.

So, we use the LockMods "action" :

```c
key <MENU> { [ NoSymbol ], actions[Group1]=[ LockMods(modifiers=LevelThree) ]};
```

(It is not necessary to describe all three groups. If the group number is greater than allowed for the key, XKB will "adjust" it until it falls within the allowed range.)

Now one subtlety remains. The fact is that a virtual modifier will not work by itself unless it is associated with some real modifier. Let me remind you that when the XKB module communicates with Xlib procedures, only the "emulated modifier set" (that is - real modifiers) is passed. And although "actions" are performed inside the XKB module, not in Xlib, to avoid "disagreements" between XKB and Xlib about the "state", it is necessary to "link" the virtual modifier to some real one.

Therefore, the last step will be - to associate some real modifier with the key (using a `modifier_map` declaration). And here a second "ambush" awaits us. In the complete configuration all modifiers (even the "unnamed" ones - `Mod1`-`Mod5`) have already been assigned. That is, each is already connected to some key and, accordingly, some symbol.

The most unpleasant thing is that client applications may react to these modifiers and change their behavior. Therefore, if we associate our `LevelThree`, for example, with the `Mod5` modifier, which corresponds to the Scroll_Lock symbol, then when the `LevelThree` modifier is "raised", applications will think that the `ScrollLock` key is pressed. And how they will behave then - varies from one to another.

Here I should explain a little - how programs react to "unnamed" modifiers. Since no function explicitly corresponds to these modifiers, programs look at the symbols associated with them.

That is, if a program detects that the `Mod1` modifier is set in the modifier "state", it will try to find the corresponding symbol. Usually this is - `Alt_L` and `Alt_R`, that is, either Alt key. Accordingly, the program considers that the Alt key is pressed and behaves according to its understanding of that key.

Therefore, to avoid any "side" effects, we need not only to associate the modifier with our `<MENU>` key, but also to "detach" this real modifier from the others. As I already said in the "adding a new group" example, it is very difficult to "detach" a modifier declared somewhere "deep inside" the includes. But fortunately, there they are bound not to scan codes, but to symbols. Therefore, if we simply remove these symbols from the scan-code descriptions in our configuration, the "modifier-symbol" link will simply be "left hanging in the air" and thus we will manage to "detach" the modifier.

So. Let's take the real `Mod5` modifier. It is used only for the `Scroll_Lock` symbol, and this symbol, in turn, is "attached" only to the `ScrollLock` key (scan code `<SCLK>`). And this is not exactly the most "frequently used" key.

Now we need to add the LevelThree virtual modifier to the `<MENU>` key description. Add a modifier_map instruction that links Mod5 to our key. And, finally, redefine the `<SCLK>` key so that it contains no mention of the Scroll_Lock symbol.

```c
key <MENU> { virtualMods = LevelThree, [ NoSymbol], actions[Group1]=[ LockMods(modifiers=LevelThree) ]}; modifier_map Mod5 { <MENU> }; key SCLK { [NoSymbol] };
```

Now we can try it and see what happens.

Of course, this is not the best solution.

- First, because we have occupied the real `Mod5` modifier (incidentally, even disabling `ScrollLock` does not always help).
- Second, our additional switch does not itself change groups, but only "waves a flag". Therefore, while switching "from Latin to Russian" always works, to switch "from one Russian to another Russian" you must not only press the additional switch, but also "click" the main one.
- And, finally, if we want to use all four groups, the solution will be even more complicated (at least two virtual modifiers will be needed, and they are already "in short supply").

Therefore, let's consider another method...

### 6.7.3. Third method (using an additional group-number variable)

Let's recall once again - what is the problem. It is that the main switch must move from one state (current group - Group1) into two different ones, depending on the state of some other key.

But the state of the additional switch can be "remembered" not only by means of a modifier.

Let me remind you that the group number can be stored in three internal XKB variables - `locked`, `latched` and `base group`, whose values can be changed independently. Moreover, the sum of these variables - `effective group` - is used to select a key's symbol.

Let me also remind you that thanks to the "group-number adjustment method" (see ["Internals" : "Keeping in range" methods for group number](#keeping-in-range-methods-for-group-number)), if the sum turns out to be one greater than the number of existing groups, the first group is obtained again, and so on.

Thus, we can make the additional switch "remember" the number of the "alternative" group in an additional "group" variable, for example - `base group`. And let the main switch manipulate the value in another variable, for example - `locked group`.

So. Let the additional switch remember - which of the "Russian" groups we need (2 or 3), for example, in the `variable base group`.

Then the main switch, to move from "Latin" to one of the "Russian" layouts, should simply zero the `locked group`. And to return back to "Latin", it must write an "offset" into `locked group` large enough for the "adjustment method" to "wrap" the value back to the "Latin" layout.

Thus we solve our problem (transition from Group1 to two different states). True, now we have a problem - how to return from different states to the same group. But that is very easy to solve. Since the keyboard is then in different states (Group2 and Group3), we can easily "attach" two different "actions" to the key, each with its own "offset" value.

Before moving on to writing the key configuration, let's clarify the question: what does it mean to "zero" a group-number variable, and - what "offsets" will we need.

There is one subtlety - although in the "configs" groups are numbered - 1,2,3..., inside XKB this means - 0,1,2...

That is, group1 - is actually 0, group2 - 1, and so on.

So. Let's first consider the task in XKB's internal values (0,1,2).

Then we have :

- first group ("Latin") - 0
- second group ("old Russian") - 1
- third group ("new Russian") - 2
- maximum group number - 2

In this case :

- if we add 2 to 1 - we get 0 again (3 is one greater than the "maximum group number")
- similarly, if we add 1 to 2 - we return to group 0 again.

Then the algorithm for the switches could be as follows :

- the additional variable (`base group`) remembers the number of one of the Russian layouts - that is, 1 or 2;
- to move from the state where the current group is "Latin" to the selected "Russian", we simply need to write 0 into `locked group`;
- and to return to "Latin" from the "Russian" state, we need to write into the `variable base group` -
    - 2, if the current group is 1;
    - 1, if the current group is 2.

However, it is not that simple. If we try to implement this in a key configuration, we will run into another "ambush".

The fact is that group-number values are "remembered" only in `locked group`. In the other variables (`base` and `latched`), they are "held" only while the corresponding key is pressed and "evaporate" from there when the key is released.

True, we have one "loophole". We can change the behavior of the key (the one that will change `base group`) and make it "sticky". Then XKB, on the first press/release of the key, will perform only the task that is performed when the key is pressed, and on the second press/release, conversely - only what is performed when the key is released.

Just note that when we finally "release" it, the value there will become 0. That is, we cannot keep "2 or 3" there, only "2 or 0", "1 or 0", and so on.

Well, fine. We will have to keep there not the "number of the alternative layout", but only an "offset" to the number. That is - not "2 or 3", but "0 or 1".

Then we will have to adjust our algorithm slightly :

- the additional variable (`base group`) remembers the "offset" from the first "Russian" layout - 0 or 1;
- to move from the "Latin" state to the desired "Russian", we must write 1 into `locked group`;
- to return to "Latin" from the "Russian" state, we must write into the `variable base group` :
    - if the current group is 1 (base is 0) - 0;
    - if the current group is 2 (base is 1) - 2.

Now, moving to the notation used in the "configs" (`group1`, `group2`, etc.), we obtain :

- additional switch :
    - well, 0 or `Group1` will be obtained there automatically when the key is "released"
    - it must "remember" `Group2` in base group,
- main switch :
    - "action" for `Group1` - write `Group2` into locked group
    - for `Group2` - write `Group1`
    - for `Group3` - write `Group3`

Let's devise the key descriptions (let them be the same `<CAPS>` and `<MENU>`)

```c
key <CAPS> { [NoSymbol],[NoSymbol],[NoSymbol], 
             actions[Group1]= [ LockGroup(group=2) ], 
             actions[Group2]= [ LockGroup(group=1) ], 
             actions[Group3]= [ LockGroup(group=3) ] 
}; 
key <MENU> { [ NoSymbol ], 
             locks= yes actions[Group1]=[ SetGroup(group=2) ]
};
```

(note : for the additional switch we again describe only one group. It can only "toggle" between two states anyway, and there is no point in making it "sensitive" to the current group.)

We can try it.

True, it must be admitted that this method is not without drawbacks either. If you start changing the alternative layout when the main switch is in the "some Russian" position - everything will be fine.

But if you "click" it when the main switch is in the "Latin" state, the results will be somewhat "strange" (you can "calculate" them yourself), since the "Latin state" is actually a "cleverly" chosen sum of two variables (`base` and `locked`).

On the other hand, one can live with this. Most likely in real work you will "adjust" the Russian layout when the main switch is in the "Russian" state, rather than preparing it in advance (when the main switch is in the "Latin" state).

I should also note that this is not the only variant of switching "using two group variables". For example, you can make the additional switch work with `locked group`, and the main one - with `base group` (if you look at the original algorithm, the main switch has a state where it "holds" 0 in its "own" variable). But this variant is no better in terms of "side effects", and perhaps more complicated to describe.

Therefore, let's stop here for now.

Especially since we still have...

### 6.7.4. "Final chord" - "detaching" from scan codes

As I have already said - it is not very good when "actions" are assigned directly in the key description (in `xkb_symbols` files).

In any case, this makes it difficult to extend our solution to the case where the role of the main or additional switch (or both) is performed not by a single key, but by a key combination.

Usually, "good practice" is to bind "actions" to some symbols (through "interpretations"), and use only symbols in the key descriptions.

Let's do this for any of the examples, for instance, the last one.

The only problem - we need to choose suitable symbols. The fact is that using ordinary symbol codes (even "exotic" ones - such as "umlauts") is not very good. Because when the key is pressed, XKB will not only perform the corresponding "actions", but also send these symbols to the application. And the application, accordingly, will try to print them.

Fortunately, the symbol set contains a group of codes that should be used only for XKB's internal needs and ignored by applications. You can find them in the file `{XROOT}/include/X11/keysymdef.h`; their names begin with `XK_ISO_`. For example :

```c
XK_ISO_First_Group XK_ISO_First_Group_Lock XK_ISO_Last_Group XK_ISO_pv_Group_Lock
```

and so on.

Of course, there are no symbols whose names imply that this symbol should "write the number 3 into locked group". But we can change the semantics of any of the symbols (especially since not every one of these symbols has semantics defined in the XKB "configs").

Let's first find out - how many symbols we need. To do this, let's count - how many different actions there are in the descriptions of both switches.

```c
LockGroup(group=1) LockGroup(group=2) LockGroup(group=3) SetGroup(group=2)
```

Total : 4.

Let's choose symbols for them. Of course, we can take any of those discussed above. But, to make them easier to understand, let's choose ones whose names at least somewhat resemble the corresponding actions.

Note that the names contain - `First_Group`, `Last_Group`, `Next_Group` and `pv_Group`.

Let's assume that for our case :

- `First_Group` - group=1
- `Next_Group` - group=2
- `Last_Group` - group=3

Then it is logical to choose :

- for `LockGroup(group=1)` - `ISO_First_Group_Lock`
- for `LockGroup(group=2)` - `ISO_Next_Group_Lock`
- for `LockGroup(group=3)` - `ISO_Last_Group_Lock`
- for `SetGroup(group=2)` - `ISO_Group_Lock`

Let's create the corresponding "interpretations". Let me remind you that this must be done in a file of type `xkb_compat` and, accordingly, this file must be "added" to the line in the "complete" configuration that describes `xkb_compat` specifically (not `xkb_symbols`).

So, our "addition" to `xkb_compat` (do not forget to "add" it where necessary) :

```c
xkb_compat { interpt ISO_First_Group_Lock { action=LockGroup(group=1); }; 
             interpt ISO_Next_Group_Lock { action=LockGroup(group=2); }; 
             interpt ISO_Last_Group_Lock { action=LockGroup(group=3); }; 
             interpt ISO_Group_Lock { action=SetGroup(group=2); locking = True;}; 
             group 2 = AltGr; 
             group 3 = AltGr; 
};
```

(The last two instructions, "in theory", are not needed, since they should already be in the "overall configuration". But for some reason they sometimes get "lost".)

And the symbol descriptions (in `xkb_symbols`) will now look like :

```c
key <CAPS> { [ ISO_Next_Group_Lock ], [ ISO_First_Group_Lock ], [ ISO_Last_Group_Lock ] }; 
key <MENU> { [ ISO_Group_Lock ] };
```

We can try it.

This does not end our experiments with switches.

Next we will consider an even more complicated case (and other mechanisms) ...

## 6.8. Example 4 - A few more "switches"

*Source : http://pascal.tsu.ru/other/xkb/example4.html + automatic translation by Copilot*

Suppose you have a layout with four groups (XKB will not allow you any more).

And, again, the first group - "Latin". And the other three - variants of the "Russian" layout (for example - `koi8`, `alt`, `cp1251`).

And again, we want the main switch to have only two states - "Latin"/"some Russian".

Let's try to devise some switch for selecting one of the three "alternative" layouts. Clearly, one switch with two states will not be enough here (although we could make one with three states, but I will not consider it).

Let's take a radical approach - choose three keys, and let each activate its own group.

**How can this be done ?**

- [First variant - "dedicated scan codes"](#first-variant---dedicated-scan-codes)
- [Second variant - "overlays"](#second-variant---overlays)

First of all, I want to note that I cannot offer you a layout with four groups (how should I know - what you want to "put" into them).

But if you only want to experiment, you can take one of the keys (not necessarily a "letter" key) and "attach" four groups to it.

I made such a key out of the "1" key.

```c
key <AE01> { [ 1, exclam ], [ 2, exclam ], [ 3, exclam ], [ 4, exclam ] };
```

(the value of the key reflects the current group number :-).

So.

### 6.8.1. First variant - "dedicated scan codes"

Let's take as a basis the method considered in the previous examples - two variables for the group number.

Let our additional variable (for example - base group) store the number of the alternative group. For now, let's forget about the "nasty behavior" of base group (that it stores a value only while the corresponding key is pressed).

Then let the main switch manipulate the value in `locked group`.

It must :

- to select "one of the Russian" layouts, simply "zero" `locked group`
- to "return" to "Latin", write a suitable "offset" into `locked group`.

To calculate the "offset", let's temporarily switch to the "internal representations of the group number" - 0,1,2...

Then :

- "Latin" group - 0
- first "Russian" - 1
- second "Russian" - 2
- third "Russian" - 3
- maximum group-number value - 3

"Offsets"

- if the current group - 0, the "offset" - 0
- if the current group - 1, the "offset" - 3
- if the current group - 2, the "offset" - 2
- if the current group - 3, the "offset" - 1

Returning to the group notation used in the "configs", the description of the key - the main switch - will be

```c
key <CAPS> { [NoSymbol], [NoSymbol], [NoSymbol], [NoSymbol], 
             actions[Group1]=[ LockGroup(group=1) ], 
             actions[Group2]=[ LockGroup(group=4) ], 
             actions[Group3]=[ LockGroup(group=3) ], 
             actions[Group4]=[ LockGroup(group=2) ] 
};
```

Everything is fine. But what should we do with the additional switch (switches)?

Let's formulate - how our switches should work.

So, we have three keys, each activating its own "Russian" layout. Since they must preserve the corresponding values in base group, we must "attach" SetGroup "actions" (with suitable arguments) to them. Naturally, since base group "holds" the value only while the corresponding key is pressed, our keys must be "sticky". But at the same time...

If we press the key responsible for the first "Russian" layout, it must write its value into `base group` and "stick". If we then press the key responsible for the second "Russian" layout, it must :

- "unstick" the "stuck" key
- perform its own "action"
- and, in turn, "stick".

The third key (of the additional switches) must work similarly.

But what I have just described is exactly the behavior of keys belonging to one ["radio group"](#radio-groups).

Well, excellent! Let's combine our three additional switches into a radio group, attach `SetGroup` to them with the corresponding arguments, and... that's all.

However, the "catch" in this solution (how could we do without a "catch"?) is that it is the key (scan code) itself that "sticks", not its individual "action" (or symbol). That is, we will need three keys that will be used only for these purposes and nothing else, since even if we "attach" some other symbols to them (well, for example, on another shift level), we still will not be able to use them. Because :

- the key will "stick" in any case, regardless of which group and level are selected;
- once it has "stuck", it is impossible to use it until it "unsticks".

So. We will have to dedicate three keys on the keyboard solely to switching the "alternative" "Russian" groups, and nothing else.

(Do not be upset, we will remove this limitation later :-)

I suggest taking the `F10`, `F11`, `F12` keys. They are next to one another and are used relatively rarely.

We can write their descriptions (these are scan codes `<FK10>`,`<FK11>`,`<FK12>`)

```c
key <FK10> { radiogroup=2, [NoSymbol], actions[Group1]=[ SetGroup(group=2) ] }; 
key <FK11> { radiogroup=2, [NoSymbol], actions[Group1]=[ SetGroup(group=3) ] }; 
key <FK12> { radiogroup=2, [NoSymbol], actions[Group1]=[ SetGroup(group=4) ] };
```

Note that the radio-group number must be greater than one. Actually, this is an XKB "bug", all the more unpleasant because `xkbcomp` will not "object" if you declare radio group number 1, but the X server will then "go crazy".

Now we can try it.

It should be noted that there is one more small inconvenience. At the very beginning, before any of the radio-group keys has been pressed, it turns out that none of the alternative "Russian" layouts is selected and the main switch will not switch anything.

But after the very first press of one of the "additional switches", everything will work as intended. (Apart from the fact that, again - the alternative group number must be changed only when the main switch is in the "Russian" position. Otherwise the results are not very pleasant).

### 6.8.2. Second variant - "overlays"

Of course, the previous variant has a very serious drawback - three keys are "withdrawn from general use".

Let's try, after all, to give them back.

This problem would be easy to solve if we could freely add new keys to our keyboard (not symbols, but actual - physical keys).

Although this sounds like idle fantasy, it is not meaningless. Of course, we cannot make a new physical key on the keyboard, but we can add scan codes to existing keys.

Let me remind you that if a key belongs to an ["overlay group"](#overlay-group) (`overlay`), it can emulate pressing another key (with another scan code); naturally, that other key does not have to be physically present on the keyboard and may be entirely "virtual". Moreover, the key that will emulate the "virtual" one does not have to do so all the time. To make it enter this mode, the ["control flag"](#xkb-state-control-flags-xkb-controls) `Overlay1` (or `Overlay2`) must be "raised", and at all other times it can perform its "main duties".

In turn, the "control flag" can be "set" using a special "action" (just like `SetGroup` or `SetMods`), and it can be arranged so that this flag is "held" only while the corresponding key is pressed.

So. Let's first declare the scan codes of the "virtual" keys. Let's look in the file of type `xkb_keycodes` (most likely yours is `keycodes/xfree86`).

You can notice that scan codes from 9 to 120 are used for real keys (well, actually - even fewer - depending on the keyboard type).

That is, for our purposes we can safely take scan codes, for example : 121, 122, 123.

Let's create an "additional" file for the keycodes description (do not forget to "add" it to the complete configuration in the line describing `xkb_keycodes`).

```c
xkb_keycodes { <RUS1> = 121; <RUS2> = 122; <RUS3> = 123; };
```

(let me remind you that the "scan-code name" may be arbitrary, but no longer than 4 characters).

Now we can remove our "actions" from the real keys `<FK10>` - `<FK12>` and "attach" them to our virtual ones (simply change the scan-code names) :

```c
key <RUS1> { radiogroup=2, [NoSymbol], actions[Group1]=[ SetGroup(group=2) ] }; 
key <RUS2> { radiogroup=2, [NoSymbol], actions[Group1]=[ SetGroup(group=3) ] }; 
key <RUS3> { radiogroup=2, [NoSymbol], actions[Group1]=[ SetGroup(group=4) ] };
```

Next we need to decide which real keys we will assign the task of emulating our virtual keys.

Since this does not "infringe" upon the real key (its main duties) in any way, we can choose whatever is most convenient for us. We could choose the "number" keys - 1, 2, 3. Or some "letter" keys, for example - `K (koi8)`, `A (alt)`, `W (Windows)`.

I will settle on the first variant.

So. The description of the real keys (we need not write them again, but can simply add the necessary line to the descriptions that should already be in our layout) :

```c
key <AE01> { overlay1 = <RUS1>, [ 1, exclam ], [ exclam, 1 ] }; 
key <AE02> { overlay1 = <RUS2>, [ 2, at ], [ quotedbl, 2 ] }; 
key <AE03> { overlay1 = <RUS3>, [ 3, numbersign ], [ apostrophe, 3 ] };
```

All that remains is to choose the key that will "wave the flag" and turn our real keys into virtual ones. In principle, this could be not a single key, but a key combination, but remember that together with this "combination" we will also have to press one of the "virtual" keys (will you have enough fingers ?).

I will settle on the same `<MENU>`.

We need to "attach" the "action" `SetControls(controls=overlay1)` to it. Let me remind you that this "action" "holds" the flag only while the key is pressed. That is, the 1-2-3 keys pressed together with Menu (`Menu+1`, `Menu+2`, `Menu+3`) will act as additional switches. And if the Menu key is not touched, these keys work as usual.

```c
key <MENU> { [NoSymbol], actions[Group1]=[ SetControls(controls=overlay1) ]};
```

That's all. We can try it.

(If this does not work, try replacing `SetControls` with `LockControls`. Naturally, in this case the `<MENU>` key does not need to be held down. On the first press it will "enable" the `overlay1` control flag and the 1-2-3 keys will become group switches, while on the next press the `overlay1` flag will be "cleared" and the 1-2-3 keys will return to their "main work").

Here I end my examples, although one could invent another couple or three switches.

But I have described the main mechanisms (and "pitfalls"). Everything else depends on your imagination.

# 7. Why doesn't Russification through XKB work ?

*Source : http://pascal.tsu.ru/other/xkb/problems.html + automatic translation by Copilot*

- [Who is to blame ?](#who-is-to-blame-)
    - [What are "Russian letters" ?](#what-are-russian-letters-)
    - [Xlib procedures for converting codes](#xlib-procedures-for-converting-codes)
    - [What does it mean - to "set the locale" ?](#what-does-it-mean---to-set-the-locale-)
    - [`X`'s `setlocale()`](#xs-setlocale)
    - ["Correct" and "incorrect" programs](#correct-and-incorrect-programs)
    - [Why do other methods of Russification work ?](#why-do-other-methods-of-russification-work-)
    - [Why are the "wrong letters" sometimes entered ?](#why-are-the-wrong-letters-sometimes-entered-)
- [What to do ?](#what-to-do-)
    - [System configuration](#system-configuration)
    - [What to do with "incorrect" programs ?](#what-to-do-with-incorrect-programs-)
    - [Methods of "crude hacking"](#methods-of-crude-hacking)

Unfortunately, configuring XKB with a "Russian" keyboard layout - is still only "half the job".

Very often, Russian letters then are not "entered" at all, or they are entered but are "the wrong ones", or they are entered but "not everywhere" (not in all programs).

## 7.1. Who is to blame ?

### 7.1.1. What are "Russian letters" ?

Let's take the trouble to consider the problem from the very beginning.

In Unix systems, the Russian alphabet is usually understood to mean the `KOI8-R` encoding (although `iso-8859-5` or "variations on the theme" of `KOI8-R` - `KOI8-U` are sometimes used).

In this encoding Russian letters occupy codes 0xc0-0xff (Latin letters are located at codes 0x40-0x7f).

But the same range may contain :

- letters of the national alphabets of Western European countries (letters with a "hat", "tilde", "umlaut", etc.)
- the Greek alphabet
- the Arabic alphabet
- and so on.

That is, a whole bunch of different alphabets are competing for the same place in the "code table".

Attempts to accommodate this entire "zoo" in X-Window led to two bytes being allocated for a character code in the keyboard layout. The high byte stores a certain number defining the charset (character set), and the low byte - the character code itself. (In general, the idea is the same as with UNICODE, although this is not "Unicode").

Incidentally, the "Cyrillic" alphabet (not necessarily "Russian") was assigned codes whose high byte is the number 6 (the "Cyrillic" marker), while the low byte contains a code that generally coincides with the letter's code in koi8-r (although this is not particularly important, as we will see later).

These symbols are called - Cyrillic_a, Cyrillic_be, Cyrillic_tse, etc. They are usually referred to as Cyrillic codes.

So. When a key is pressed while the "Russian" layout is active, two-byte Cyrillic codes should reach the program.

But the problem is that most programs internally store strings (and display them on the screen) as sequences of bytes. That is, the two-byte codes entering the program must be converted into single-byte ones. In doing so, naturally, some information (the character's belonging to a particular national alphabet) is lost.

### 7.1.2. Xlib procedures for converting codes

For this conversion `Xlib` has two procedures - `XLookupString` and `XmbLookupString` (`mb` means - "multi byte"). These subroutines receive a "key press" (or release) message (Key pss Event) as an argument, and a single-byte character code should be produced "at the output". (Strictly speaking, there is another similar procedure - `XwcLookupString` (`wc` means - "wide char"). But it is used extremely rarely.)

It should be noted that in most modern programs the choice of a particular procedure is made as follows.

`XLookupString` is more "ancient" and more "stupid". `XmbLookupString` is more complex and more flexible, but in its operation it uses the "input context" of the current "window". Without going into details, we can say that an "input context" is an object describing the peculiarities of input into "its window", and containing a list of "methods" for various conversions of incoming character sequences.

Therefore, most "`X`" programs try to create an input context for their "windows". And, if they succeed, they use `XmbLookupString`, while if for some reason an input context cannot be created, they use `XLookupString`.

Now then. To avoid confusion between alphabets, both procedures rely on the "current locale" (which, among other things, defines the "national" alphabet with which the system is currently working).

If you do not know what a locale is, I can recommend the site - ["Locale AS IS"](https://www.sensi.org/~alecv/locale/), where this is explained in considerable detail (and in Russian!).

Here I will only note that ...

- programs usually learn the current locale from the "environment variables" `LANG`, or `LC_ALL`, `LC_CTYPE`, etc.;
- for each locale in the system there is a set of files containing all the "language-dependent" information (and, accordingly - alphabet-dependent information);
- in the X-Window system (which can be regarded as a separate OS), the main files describing "locale categories" are the `XLC_LOCALE` files, distributed among separate subdirectories in the `X11R6/lib/X11/locale` directory. Each subdirectory corresponds to one particular locale.
- `Xlib` procedures use certain values (which ones exactly - we will consider a little later) described in the `XLC_LOCALE` file.

In addition, it should be noted that there is no such thing as "no locale". If a locale is not specified by "environment variables", or is specified but the system has difficulty finding the necessary files, the locale - "`C`" will be used.

Now then. At startup, the program must set the required locale (we will discuss this in a little more detail below). The `Xlib` library will find the corresponding file describing that locale. Based on this description, the `*LookupString` procedures will decide - how to convert two-byte codes (in our case - Cyrillic codes) into single-byte characters.

If we look a little deeper into the operation of these procedures, we can see that

- both procedures rely on a locale parameter (more precisely, it is called a class) - `encoding_name`;
- the value of this class (for working with Cyrillic) must be `KOI8-R` or `ISO8859-5`;
- depending on the value of this class...
    - if it is `KOI8-R` - Cyrillic codes are converted into single-byte `koi8-r` codes
    - if `ISO8859-5` - Cyrillic codes are converted into `iso8859-5` codes
    - if neither - Cyrillic codes are not converted into anything at all. That is, a zero-length string is returned "at the output". This is what looks like "Russian letters are not entered".

(It should be noted that these names are "hard-coded" into the `Xlib` library together with the recoding tables. Therefore, they cannot be changed, or new ones added, through any external files.)

Incidentally, if the locale is "none" (that is - "`C`"), or `encoding_name` is not defined, codes for the "national alphabets of Western Europe", which occupy the same place in the code table as `koi8-r`, are entered normally. But if Cyrillic codes are converted normally, then, conversely - input of "Western European" symbols is "suppressed".

In addition, there are differences in how the two `*LookupString` procedures work.

- `XLookupString` first tries to obtain `encoding_name` from the "environment variable" `_XKB_CHARSET`. If such a variable exists, its value is used and there is no need to set the locale.
- `XmbLookupString`, by contrast, not only absolutely requires the correct locale, but also uses the values of two classes in its operation - encoding_name and ct_encoding (ct - "compaund text"). Therefore, for it to work normally, the values of these two classes must match (at least - for "Cyrillic").

### 7.1.3. What does it mean - to "set the locale" ?

Of course, it is better to read about this in the man pages or the already mentioned ["Locale AS IS"](https://www.sensi.org/~alecv/locale/).

But I will try to describe briefly the main points of this procedure.

First, it should be noted that there is a "system" locale (or "libc locale"), which affects the operation of `libc procedures`, not "`X`" ones.

In X-Window there is something like an "extension" of this locale - additional files describing parameters that affect the operation of `Xlib procedures`.

In order for a program to "configure" `libc` for the required locale, it calls the `libc` procedure - `setlocale()` - at the beginning.

A call to this procedure has three forms (perhaps they are not usually called that, but it will be easier for me to refer to them)

1. `setlocale(..., "ru_RU.KOI8-R")` - the call explicitly specifies - which locale must be set;
2. `setlocale(..., "")` - in this case the procedure tries to take the name of the corresponding "locale category" (what that is, I will not explain), specified by the first argument, from the environment variable "of the same name"; if there is no such variable, then from the LANG environment variable, and if that is also absent, the locale will be "none", that is - "`C`".
3. `setlocale(..., NULL)` - this is more of a "get" than a "set", since it does not set anything, but instead - returns the name of the locale that was set using one of the first two forms of `setlocale()`.

So. To "set the locale" (the "libc" one), a program calls `setlocale()` in the first or second form. Usually the second form is used, since it allows the user to change the current locale flexibly using environment variables.

If the program is an "`X`" program, that is, it uses `Xlib`, then during the first calls to locale-dependent `Xlib` procedures, the "`X`" locale is configured.

It should be noted that this is done automatically. That is, no additional calls are required.

The corresponding `Xlib` procedures obtain the name of the current "libc" locale using the "third form of the call" to `setlocale()` (this is important!) and use that name to try to find the corresponding file (`XLC_LOCALE`) containing the "`X`" locale components.

To do this, they look for the appropriate subdirectory in the `X11R6/lib/X11/locale/locale.dir` file. If the name is not found there, they first try to "substitute" it using the `X11R6/lib/X11/locale/locale.alias` file, and then, again, find it using locale.dir. (The contents of these files are fairly clear without further explanation.)

If even after this "nothing suitable" is found, the "`X`" locale "`C`" is used (although the "libc" locale may be different).

Thus, to "configure the locale", both the "system" and the "`X`" one, it is necessary to call the "libc" `setlocale()` procedure at the beginning of the program.

And here there is one subtlety...

### 7.1.4. `X`'s `setlocale()`

The fact is that `Xlib` procedures use the "third form" of the call to the "libc" `setlocale()` to find out the name of the "current locale".

But, in case the "system" `libc` does not have such a procedure, `Xlib` contains a "stub" - (actually, it is called `_Xsetlocale()`), which can be called instead of the system `setlocale()`.

For the "stub" to work, the `Xlib` library must be built with the "option"

```c
#define X_LOCALE
```

(in this case calls to `setlocale()` are automatically replaced with calls to `_Xsetlocale()`)

It should be noted that `X`'s `setlocale()`, although called in exactly the same way as the "system" one (the same three forms of call), has some differences in the "second form" (the most popular way of setting the "current locale").

- Categories (the first argument) can only be `LC_ALL` or `LC_CTYPE`.
- In this case it tries to obtain the locale name from the `LC_CTYPE` environment variable and, if that fails - `LANG`.
- It pays no attention to the `LC_ALL` environment variable (even if the first argument is the "category" `LC_ALL`).

And, naturally, this "stub" sets only the "`X`" locale parameters, not the "libc" ones.

Now then. Problems may arise if, for some reason, `Xlib` on your system was built with the `X_LOCALE` "option", even though the corresponding procedure exists in `libc`.

Then a call to `setlocale()` from `libc` will remember the locale name in its internal variables, while `Xlib` procedures will ask their own "stub" for the "current locale", which, naturally, does not know it.

If your `Xlib` was built with `X_LOCALE`, then programs too must call not the "system" setlocale(), but the "`X`" one.

For this, before the call to setlocale() there must be

```c
#define X_LOCALE
#include <X11/Xlocale.h>
```

If `Xlib` is "normal" (that is, relies on the "system" `setlocale`), these lines are not needed. (Although, of course, `#include <locale.h>` will be needed.)

### 7.1.5. "Correct" and "incorrect" programs

So. We can say that programs may be "correct" and "incorrect" in terms of "setting the locale".

"Correct" programs call `setlocale()` at the beginning and "Russian letters are entered" in them (provided, of course, that your environment variables point to an existing `XLC_LOCALE` file).

"Incorrect" programs "forget" to set the current locale (accordingly, they use the "`C`" locale) and "Russian letters are NOT entered" in them (although "Western European" letters are entered perfectly).

### 7.1.6. Why do other methods of Russification work ?

Besides "Russification through XKB", "old" methods are often used - "loading `xmodmap`" and "keyboard switching programs" (`xruskb`, `xes`, etc.).

In general, the fundamental difference between them is that ...

- `Xmodmap` "honestly" places Russian letters in the second group of the symbol table (using core protocol functions, not XKB) and defines a key - the switch between groups.
- And the switching programs "stay resident" in memory and, on every layout switch, simply "brazenly" rewrite the first group of the symbol table.

What they have in common is that they use not Cyrillic codes for Russian letters, but their single-byte equivalents. Which, actually, in X-Window are reserved for characters of the national alphabets of Western Europe ("umlauts", "tildes", etc.)

That is, "incorrect" programs (working with the "C" locale) perceive them as "native".

Problems arise precisely with "correct" programs that set a "Cyrillic" locale. But these are usually dealt with using "shamanic" methods - either the "environment variables" are set so that they do NOT point to a "Cyrillic" locale, or the line describing encoding_name is removed from `XLC_LOCALE` (it is by this that `*LookupString` "guesses" that only Cyrillic codes are permitted).

### 7.1.7. Why are the "wrong letters" sometimes entered ?

I hope you understand - why it happens that "Russian letters are not entered" or "are entered, but not everywhere" (they are not entered if the program is "incorrect").

Why, then, does it happen that they "are entered, but are the wrong ones"?

Well, first, perhaps your program uses the "wrong fonts".

In ordinary "fonts", "Western European" characters occupy the positions of "Russian" letters (which have the same codes as Russian letters in `koi8-r`).

Second, it may be that your locale is configured incorrectly (through environment variables). That is, it points to a "Russian" `XLC_LOCALE`, but not for `KOI8-R` encoding, rather for `ISO8859-5`. Such a situation may occur if you use an "abbreviated" locale name (`ru`, `ru_RU`, `ru_SU`, `russian`), which in locale.alias points to the "`ru_RU.ISO8859-5`" locale.

And, finally, strange as it may sound, there may be a bug in `Xlib`. The fact is that `XFree86 3.3.3` contains just such a bug in `Xlib`. Because of it, Cyrillic codes are recoded into `iso8859-5` if encoding_name is `KOI8-R` (if encoding_name is `ISO8859-5`, nothing will work at all, since those are, in turn, confused there with Arabic).

## 7.2. What to do ?

So what should be done ?

Let's first find at least one program that works correctly with "XKB Russification". We will decide what to do with "incorrect" programs later.

It is best to take `xterm`, provided, of course, that it comes from the same "package" as the X server. That is, it was built with the "current Xlib" and with the same "options" as `Xlib`.

### 7.2.1. System configuration

If your keyboard has already been Russified by some "old" method (using `xmodmap` or Russification programs xruskb, xes, etc.), remove them. They will only get in the way. In any case, if it becomes "really necessary", you can restore them later.

In short, make sure that you do not have a Russian .`Xmodmap` in your home directory (and/or in `{XROOT}/lib/X11/xinit/`) and that no `xruskb` starts automatically when "`X`" starts.

So. First of all, make sure that your "Russian fonts" are installed correctly. To do this, take text "typed" in `koi8` (for example, in some "console" program). If it is readable normally in `xterm`, the fonts are "correct". (I will not describe here how to install "Cyrillic" fonts. There are enough instructions on this topic on the Internet.)

Next. Check that your locale is set correctly. Usually it is set by the `LANG` environment variable. Make sure that the value of this variable points to existing files for the "libc" locale (in `/usr/share/locale`) and the "`X`" locale (through locale.dir and, if necessary, `locale.alias`).

Do not rely on the output of the `locale` command. In some cases it may show something slightly different from what the `setlocale()` procedure called inside applications does.

If there are problems, you can use my little test program [testXlc](./testXlc.tgz).

It determines :

- the "system" locale,
- the locale for `Xlib`,
- the full path to the `XLC_LOCALE` file,
- the values of certain "`X`" locale classes,
- including - "encodingName" (which affects the operation of `*LookupString`).

To "build" this program, enter the commands in sequence :

```sh
xmkmf
make
```

It should also be noted that this program uses internal `Xlib` procedures (not intended to be called from applications). Therefore, there is no guarantee that it will "build" and work correctly in all versions of XFree. In any case, it should give the required result in versions 3.3.2, 3.3.3, 3.3.3.1.

Next. You can check that XKB really switches to the "Russian" layout and produces Cyrillic codes.

For this you can use the `xev` program (if it is not on your system, you can find it in `XFree86-contrib`).

Actually, it is a "universal tester" of "events" (X events). It should be launched from `xterm`. When keys are pressed it should print something like this :

```sh
Keypss event, serial 21, synthetic NO, window 0x5800001, root 0x25, subw 0x0, time 3744190622, (533,270), root:(610,437), state 0x2000, keycode 38 (keysym 0x6c6, Cyrillic_ef), same_screen YES, XLookupString gives 0 characters: "" KeyRelease event, serial 21, synthetic NO, window 0x5800001, root 0x25, subw 0x0, time 3744190755, (533,270), root:(610,437), state 0x2000, keycode 38 (keysym 0x6c6, Cyrillic_ef), same_screen YES, XLookupString gives 0 characters: ""
```

Note that if your keyboard is switched to "Russian mode", the third line of the message should contain the name of the key's Cyrillic code.

Incidentally, `xev` is an "incorrect" program. If you make it "correct" by adding a call at the beginning (and "rebuilding" it)

```c
setlocale(LC_CTYPE, "");
```

then it will also show the result of translating Cyrillic codes into `koi8-r` (or `iso8859-5`), for example :

```sh
Keypss event, serial 21, synthetic NO, window 0x5800001, root 0x25, subw 0x0, time 3744190622, (533,270), root:(610,437), state 0x2000, keycode 38 (keysym 0x6c6, Cyrillic_ef), same_screen YES, XLookupString gives 1 characters: "ф" KeyRelease event, serial 21, synthetic NO, window 0x5800001, root 0x25, subw 0x0, time 3744190755, (533,270), root:(610,437), state 0x2000, keycode 38 (keysym 0x6c6, Cyrillic_ef), same_screen YES, XLookupString gives 1 characters: "ф"
```

And, finally, you need to make sure that you do not have XFree86 3.3.3 (although we should have started with that :-).

(I ought to write a simple "tester" that checks whether `*LookupString` works correctly with a known correct `encoding_name`. But for now the "modified" `xev` will do. Incidentally, it uses only `XLookupString`.)

So, if

- you have "Cyrillic" fonts installed;
- the `testXlc` program showed that the names of the "system" and "`X`" locales match, and the value of `encodingName` is `KOI8-R`;
- `xev` shows Cyrillic codes;
- the "corrected" `xev` translates them into normal `koi8-r` codes;

then your system is configured. And "correct" programs should work normally.

But what to do with "incorrect" programs - is a separate discussion...

## 7.3. What to do with "incorrect" programs ?

*Source : http://pascal.tsu.ru/other/xkb/problems1.html + automatic translation by Copilot*

Actually, the first answer - find out whether these problems have been solved in the latest version of the program. Perhaps there is no longer any need to "fight". And only if the problems remain, then ...

Before trying to offer any recipes, I would like to divide all "incorrect" programs into several categories.

- [Programs "in source code"](#programs-in-source-code)
- [Multilingual programs](#multilingual-programs)
- [Programs "in binaries"](#programs-in-binaries)

### 7.3.1. Programs in "source code"

If programs are available "in source code", they can be fixed. Usually, it is enough to insert a call to `setlocale()` somewhere near the very beginning of the program (and persuade the authors or maintainers - to include this call in the official distribution).

Do not forget about the "X stub" `setlocale()`.

If your `Xlib` was built with `X_LOCALE`, then ...

- The most correct thing - "throw out" your"`X`"installation and install a "normal" one.
- If this cannot be done, then "cure" the programs using `X`'s `setlocale()` as well (I have already written what needs to be done for this).

It should also be noted that "curing" does not always require `setlocale(...)` specifically. Some "toolkit" libraries have their own functions that perform the same actions. Ultimately, they call the same `setlocale()`, but they may also perform some additional configuration necessary for the operation of the other subroutines of their "toolkit".

Naturally, programs using these "toolkits" are better fixed using their "native" locale-configuration routine.

For example. The `Xt` library, which works "on top of" `Xlib` and, in turn, forms the basis of the popular `Xaw*` and `Motif` (`lesstif`) "toolkits", has its own procedure for setting the locale in an application.

Therefore, as stated in Andrey Chernov's documentation ([about "KOI8-ifying" of everything - broken link : http://nagual.pp.ru/%7Eache/koi8.html]()):

If a program uses one of the listed "toolkits" (`Xt`, `Xaw*`, `Motif/lesstif`), then to fix it, it is better to insert a call to the `XtSetLanguageProc` procedure, for example in this form

```c
XtSetLanguageProc(NULL, NULL, NULL);
```

The GTK library also has its own procedure - `gtk_set_locale()` (without arguments). Although it does practically the same thing as an ordinary `setlocale(...)`, at least it also produces various diagnostic messages, "if something is wrong".

Another problem to pay attention to when "fixing" programs - fonts. Some programs may have the names of the fonts with which they should display entered characters "hard-coded" into them.

Unfortunately, I cannot give any general recommendations for this case. I will only note that ...

- if Russian letters "are entered, but not correctly" (that is, some "Western European" characters are printed instead of Russian letters)
- and it is impossible to correct the "font" in any settings (configuration files)
- then it makes sense to look in the "source code" - perhaps the full "font" names are specified there.

And finally, special problems may arise with "multilingual" programs ...

### 7.3.2. Multilingual programs

These are programs that try to provide input in several languages and, accordingly, input of characters from several "incompatible" alphabets (Western European, Russian, Greek, etc.). Usually, these are various editors and "word processors" (Lyx, emacs, etc.)

As I have already said, the Xlib procedures responsible for translating key codes into single-byte characters (`XLookupString`, `XmbLookupString`) produce "at the output" only those characters that are "permitted" in the current locale. That is, if the current locale is Russian, only Russian letters will be converted into byte codes, while, for example, Greek or "Western European" ones will be suppressed. And conversely, with a Greek locale, these procedures will suppress input of Russian letters.

Therefore, multilingual programs simply ignore the single-byte codes returned to them by the `X*LookupString` procedures, and use two-byte key codes (symbols in XKB terminology) and interpret them directly according to their own understanding.

Unfortunately, far from all these programs correctly understand - what to do with codes of the `Cyrillic_*` type.

Naturally, "curing" these programs with `setlocale()` is useless. First, most of them already use this call anyway. And second, setting the locale will only affect - which characters will be suppressed during conversion, and which will not. As I have already said, this is precisely what multilingual programs are not interested in.

Unfortunately, there are no general recipes in this case either. But, on the other hand, some such programs do not even need to be "patched". They can be told that "Cyrillic codes" are ordinary "letter" codes, using their own configuration files.

Some solutions can be found ...

- A "cure" for xemacs can be found on Alexey Vyskubov's site - [emacs.zip](./emacs.zip) .
- The same for Lyx (and some other programs) on the website ["Penguin in a Tie"- link to https://web.archive.org/](https://web.archive.org/web/20190215213504/http://ppg.ice.ru/).

Incidentally, fixes for the popular Tcl/Tk "toolkit" can be found on Viktor Wagner's site - [http://www.ice.ru/~vitus/tcl/locale-tcl.html](http://www.ice.ru/~vitus/tcl/locale-tcl.html).

### 7.3.3. Programs "in binaries"

What should be done if programs are available only "in binaries"?

Unfortunately - this is the most difficult case. Of course, we are not talking about programs whose source code is available, but for some reason you do not have it. The worst thing is that programs distributed only in "binary" form are often also "statically linked". That is, they use their own Xlib library "built into" the application itself, rather than the one on your system. Therefore, changing the "behavior" of such a program through external settings (I will discuss some of them later) is often simply impossible.

In this case, the most correct thing - try to persuade the authors to make the appropriate fix.

But in some cases one of the "hacker" methods may help ...

### 7.3.4. Methods of "crude hacking"

#### 7.3.4.1. First method - the worst one

You can "roll back" to the methods used by xmodmap.

To do this, in the keyboard layout, Cyrillic codes must be replaced with single-byte `koi8-r` codes (the layout can be obtained [here](./ru-koi-2gr)). Then "incorrect" programs will begin to recognize them, taking them for "Western European" characters.

And so that "correct" programs do not "suppress" them, you need to "spoil" `XLC_LOCALE` for `koi8`. To do this, it is enough to "comment out" (or remove altogether) the line with encoding_name in the `koi8-r/XLC_LOCALE` file.

This method will work with almost all applications. Even with "statically linked binaries". Although problems may arise with some multilingual programs. But it is also, as I have already said - the worst one. In essence, it is a "return to the old ways". For the sake of a few old "stupid" programs, all new "correct" programs will have to be deceived.

#### 7.3.4.2. Second method - much better

The idea for this method belongs to Alexander Kanavin (although he implemented it a little differently).

Since "incorrect" programs, by forgetting to set the required locale, use the "`C`" locale, we can "slip" a Russian locale to them instead of `C`, for example - `ru_RU.KOI8-R`.

To do this, it is enough to add a line to the "locale aliases" file (`X11R6/lib/X11/locale/locale.alias`)

```
C ru_RU.KOI8-R
```

Thus, "correct" programs will use the correct locale - `KOI8-R`, while "incorrect" ones will receive the same `KOI8-R` instead of `C`.

Unfortunately, this method is not ideal either.

- First, this is a "local hack" (for territories with a predominantly "Russian-writing" population :-). Therefore, it has no chance of being included in official XFree distributions. And consequently, these actions will have to be repeated every time a new version of "`X`" is installed.
- Second, it may also "fail to work" for "statically linked" programs.
- And finally, by doing so you will "spoil" the "C" locale, and if some program requires precisely that one, then ... things will be bad. (I can hardly imagine - who needs exactly such a "locale", but - who knows.)

#### 7.3.4.3. Third method - the most correct one

Another method is described in ["Example 2 - Adding a new "old" keyboard layout"](#example-2---adding-a-new-old-keyboard-layout).

It introduces two Russian layouts - one for "incorrect" programs, the other - for "correct" ones.

[This layout](./ru-koi-3gr) can be placed in `X11R6/lib/X11/xkb/symbols`, renaming it to ru (or adjusting the name of the Russian layout in other `XKB` configuration files).

Then the "group-switching" key will cycle through three groups, which of course is not very convenient in practice. To "make life easier", you can use my [keyboard indicator/switcher xxkb](./xxkbb). (To work with three layouts, the xxkb settings need to be changed slightly. This is described in detail in the corresponding [instructions]() **<font color="red">add link</font>**.)

As I have already noted, this method - is the most correct one. "Correct" programs will work with the "correct" layout (if you configure `xxkb`, this layout will be enabled "by default"), while for "incorrect" programs you will have to select the "incorrect" layout when starting such a program. There are, of course, some inconveniences in this, but `xxkb` will minimize them.

# 8. Programs related to XKB

*Source : http://pascal.tsu.ru/other/xkb/programs.html + automatic translation by Copilot*

- [`xkbcomp`](#xkbcomp)
- [`setxkbmap`](#setxkbmap)
- [`xmodmap`](#xmodmap)
- [`xkbwatch`](#xkbwatch)
- [`xkbvleds` and `mxkbledpanel`](#xkbvleds-and-mxkbledpanel)
- [`xkbevd` and `xkbbell`](#xkbevd-and-xkbbell)
- [`xkbprint`](#xkbprint)
- [A program for editing layouts - `xkeycaps`](#a-program-for-editing-layouts---xkeycaps)
- [Indicator-switchers](#indicator-switchers)

## 8.1. `xkbcomp`

This is the most important program. In any case, it runs every time "`X`" starts in order to translate XKB configuration files into a binary format understood by the X server itself. (As the name suggests, it is the "XKB compiler").

But what is more useful is that it can also be invoked "manually". In this case, it can perform the reverse conversion as well - from binary form into a "human-readable" configuration file. And most usefully - it can exchange data (write and read) directly with a running X server.

That is, it can be used to load a new XKB configuration into the X server while it is running, or conversely - read the current configuration and convert it into a "readable" format.

The latter is important too. Since the complete configuration is assembled from the contents of many files/blocks (remember that any file can contain an `include`), it is not so easy to understand - what should result from such an "addition". With `xkbcomp`, you can "extract" the "combined" configuration from the X server (in the form of a complete `xkb_keymap`).

Complete information about `xkbcomp` can be found in the corresponding `man` page.

Therefore, I will give only examples - how to "exchange information" with the X server. Actually, if an X server needs to be specified as the source or destination of data, this can be done (as stated in `man X`) in the form

```
hostname:display_number.screen_number
```

In the simplest case, when the X server is running on your own machine, with only one server and one "screen", this sequence looks like "`:0`".

Thus, to read the current XKB configuration you can use the command

```sh
xkbcomp :0 outfile
```

(you can even omit `outfile`, in which case the program will invent a name for the output file itself, such as `server-0.xkb`).

Also note the `-a` (all) and `-dflts` (defaults) options. With them, the output information will be more complete.

Correspondingly, to load a new configuration you can use the command

```sh
xkbcomp xkbfile :0
```

It is assumed that `xkbfile` in this case is a file of type `xkb_keymap`. Although it may not directly contain all the necessary descriptions (as happens in the output file when reading from the X server), but only refer through `include` to the component files of the complete configuration.

Incidentally, `xkbcomp` looks for these files first in the current directory and, if it does not find them, in the configuration "database" (`X11R6/lib/X11/xkb/`).

Examples of creating your own configuration files to "feed" to xkbcomp can be found in "[Examples of modifying the XKB configuration: Where shall we experiment](#examples-of-modifying-the-xkb-configuration)"

## 8.2. `setxkbmap`

Another utility that allows you to change the XKB configuration "on the fly".

Perhaps its main advantage over `xkbcomp` is that it understands configuration specifications in the form `rules`-`model`-`layout`... (`xkbcomp` does not understand these words).

On the other hand, `setxkbmap` can take data only from files in the configuration "database" (and only on the same machine where the X server is running). That is, if you create your own configuration file, then before using `setxkbmap` you need to place this file in the right location (in the corresponding subdirectory) of the "database". (Incidentally, `setxkbmap` also does not understand input data in the form of `xkb_keymap`, although this is simply a program "glitch".)

Incidentally, if you use it to change the Russian layout, do not forget that the ru file and all its "variations" usually contain only a "partial" keyboard description.

If you execute a command such as

```sh
setxkbmap -symbols ru
```

then the result will be very unpleasant. All your "non-letter" keys will "stop working", including Esc, BackSpace, Enter (!) and so on.

Therefore, the correct command should look like

```sh
setxkbmap -symbols "en_US+ru"
```

The most useful application of this program - "resetting" XKB to its initial state after unsuccessful experiments with your own configuration files. :-)

If you run it without parameters, it will read the configuration described in `XF86Config` and load it.

More details about this utility can be found in the corresponding man page, and a brief summary of options can be obtained with the command

```sh
setxkbmap -?
```

## 8.3. `xmodmap`

Strange as it may seem, this program can also be used to work with XKB. It simply works with the keyboard module using the "old" protocol (core protocol). But since XKB understands this protocol "for compatibility reasons", it can readily accept tables loaded using `xmodmap`.

Naturally, by using `xmodmap` you lose all the additional capabilities of XKB. But it can certainly be used for the simplest keyboard-layout corrections.

The only thing I would advise against - using the widely distributed files for Russifying the keyboard in `xmodmap` format (.Xmodmap). Why this should not be done is explained in "[Why doesn't Russification through XKB work](#why-doesnt-russification-through-xkb-work-)".

Read the corresponding man page for details about this program. (But if you do not know what `xmodmap` is, then ... it is better not to know :-).

## 8.4. `xkbwatch`

This little utility shows the current state of "virtual" and "real" modifiers. Unfortunately, it has a very "modest appearance" (no labels - just some nameless "lights") and, moreover, there is no documentation for it. (It looks as though the authors wrote it "just for themselves", but for some reason put it into the distribution. :-)

In fact, if you know - exactly what it displays, `xkbwatch` can be quite useful when debugging your own configuration files.

So, filling in the gaps in the description, here is a table explaining the meaning of the `xkbwatch` indicators

||  |  |  |  |  |  |  |  |
|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
|base| O | O | O | O | O | O | O | O |
|latched| O | O | O | O | O | O | O | O |
|locked| O | O | O | O | O | O | O | O |
|effective| O | O | O | O | O | O | O | O |
|real| O | O | O | O | O | O | O | O |
|| Mod5 | Mod4 | Mod3 | Mod2 | Mod1 | Control | Lock | Shift|

## 8.5. `xkbvleds` and `mxkbledpanel`

The `xkbvleds` utility is intended to display the state of XKB virtual indicators (including those that have "real" counterparts in the form of LEDs on the keyboard).

Unfortunately, it is made in the same ascetic style (no labels) as `xkbwatch`. And likewise has no documentation.

Therefore, I will not tell you anything about it (although it even has some options), but will advise you to forget about it and, if you want something similar, use another analogous utility - `mxkbledpanel`.

This utility has a more "human face". All indicators are labeled (naturally - those that are actually used; let me remind you that XKB can have up to 32 virtual indicators, but that does not mean that all of them are used in a particular configuration).

In addition, this program also allows "feedback", if this is provided for in the configuration (for more details - see "[A little about XKB internals":"Indicators](#indicators)" and "[Description of indicator behavior](#indicator-behavior-description)":drivesKeyboard). That is, by "clicking the mouse" on an indicator, you can turn it on/off and thereby change the corresponding XKB state. (Incidentally, thanks to this, `mxkbledpanel` can serve as the simplest "RUS/LAT" indicator-switcher).

The drawbacks of this program are that, first, it requires Motif to build (although lesstif should suffice), and second - it is not included in XFree distributions. It can be found, for example, at : \
[ftp://ftp.x.org/pub/unsupported/Motif/mxkbledpanel/](ftp://ftp.x.org/pub/unsupported/Motif/mxkbledpanel/) \
https://xorg.freedesktop.org/releases/unsupported/Motif/mxkbledpanel/

## 8.6. `xkbevd` and `xkbbell`

Judging by its name, `xkbevd` - "XKB event daemon". As stated in man `xkbevd`, "this command is very 'rough'... we offer it more as a 'rough prototype' for developers than as a tool for 'end users'".

Basically, it receives bell events and can serve as a "musical add-on" (for more details see "[XKB internals: Bell features extension](#bell-features-extension)").

However, `xkbevd` itself does not play sounds. Its configuration file can specify the name of a program for playing sounds and the correspondence between a "sound name" and an audio file to be passed as an argument to that program.

The `xkbbell` program, on the other hand, serves as a "tester" for the "extended capabilities of the 'beeper'". It simply sends a request to the XKB module to play a sound. Moreover, with it you can request either an ordinary "beep" (using the `-force` option), or a "musical fragment" by specifying a "sound name" as an argument.

With additional options you can simulate a request from a particular application (window).

As I have already said, `xkbbell` serves more as a "tester" than a useful utility. Although it can also be used in your own "scripts" as a command for playing sounds (naturally, at least some XKB-compatible "musical add-on" must be running).

Details about `xkbevd` can be read in the corresponding `man` page. But there is no documentation for `xkbbell`. However, you can at least see the list of options by running it with `-help`.

## 8.7. `xkbprint`

This utility generates a picture (in PostScript format) depicting the keyboard. In doing so, it uses both the geometry description (`xkb_geometry`) and the key "assignments". That is, besides drawing the keyboard geometry itself, it also labels - which symbol is generated by each key.

I do not see much use for it. Except perhaps - checking the correctness of the geometry description (in fact, nobody except this little utility uses it), and also seeing the positions of all symbols at once in the picture.

Details in `man xkbprint`.

## 8.8. A program for editing layouts - xkeycaps

Actually, there is no proper program for creating/editing keyboard layouts in XKB format.

But if you wish, you can use an "xmodmap editor" - [xkeycaps](https://www.jwz.org/xkeycaps/) for this purpose. Note that it allows up to 8 symbols to be "attached" to each key. Which corresponds perfectly to "four groups of two levels" in XKB terminology.

And although it saves the result of your work in `xmodmap` format, converting it into a file of type `xkb_symbols` is fairly simple. You can use my "script" [`modmap2xkb`](./modmap2xkb), which does this automatically (of course, the little program is very "rough". If anyone wants to improve it - welcome).

I cannot help noting that `xkeycaps` in its present form - is a rather poor editor. And it is not even that it does not work with XKB files and, accordingly, cannot be used to edit `xkb_types`, `xkb_compat`, etc. and, moreover, does not use the "geometry" from `xkb_geometry` (all the "geometries" are "hard-coded" into the program itself).

Its main drawbacks are that :

- there are no group operations - moving the symbols of all (or selected) keys into another group at once
- there is no "cut-and-paste" at all, even for a single key
- there is no way to "load" layouts from files (even in xmodmap format). You can only choose from the layouts that are "built into" the program itself.
- and finally - when saving the result, it invents the filename itself (if you want to make several layouts, you will have to rename the file manually after each save)

In short, `xkeycaps` is more of an amusing "keyboard emulator" than a full-fledged "layout editor".

## 8.9. Indicator-switchers

Despite the fact that XKB itself can support several (up to four) different layouts and easily switch them "on the fly", it sorely lacks a suitable program for convenient manipulation of layouts and display of the current state (the "lights" on the keyboard are clearly insufficient to indicate the state if there are more than two layouts).

In addition, most users have already become accustomed to "indicator-switchers" (such as `xrus`), which allow layouts to be switched not only from the keyboard but also with a "mouse click", and also display the "current language" as an icon on the display.

So which of these programs can be recommended for working "in tandem with XKB"?

It should be noted that popular "switchers" such as `xruskb`, `xes`, `cyrx`, `kikbd` (who else have I forgotten to mention?) are poorly suited to this.

First, they use layouts "in the old style", that is, not with Cyrillic codes, but with "Western European" letters. And this causes problems for "correct" programs when the locale is set correctly (more about this in "Why doesn't Russification through XKB work?").

And second, none of them uses XKB's capabilities for switching layouts, and "with every little movement" they reload the layouts into the X server themselves.

"Real" XKB switchers are -

- kkb - http://www.logic.ru/peter - :warning: dead link
- FvwmKb - http://linuxfan.com/~sparrow/software/  - :warning: dead link
- fookb - http://linux.piter-press.ru/fookb/ - :warning: dead link
- xxkb - [./xxkb/IvanPascal-xxkb.md](./xxkb/IvanPascal-xxkb.md)

Without wishing to offend anyone :-), I will nevertheless make a few remarks about these programs (possibly - somewhat belated ones).

### 8.9.1. `kkb`

> [!note]
> [EmTra - dec 2026] I didn't found sources for `kkb`

An "honest" XKB switcher. Although in recent versions the author has departed somewhat from the "XKB idea" and added "loading" of layouts during operation. But it should be noted that this is done using XKB facilities, that is, in the most optimal way.

The main drawback - the `Qt` "toolkit" is required to build it.

### 8.9.2. FvwmKb

> [!note]
> [EmTra - dec. 2026] Other possible sources for `FvwmKb` : \
> https://sourceforge.net/projects/fvwmkb/ \
> https://github.com/othalan/FvwmKB/

The main advantage of this program - it remembers the keyboard state ("language") for each open application and automatically switches it when the window focus changes. In addition, the keyboard state is displayed on the window "decorations" - with an icon, frame color, etc.

The main drawback - it is "tailored" to work with a specific window manager - Fvwm-2 (although, in time, versions for other window managers may appear).

### 8.9.3. fookb

> [!note]
> [EmTra - dec 2026] I didn't found sources for `fookb`

A very simple and "lightweight" switcher. Its main advantage - "lightness". Only standard libraries are needed to build it and, moreover, among all its counterparts it is the most compact.

Drawback - again - simplicity. :-) All the other programs have some "features" unavailable in fookb.

### 8.9.4. xxkb

I will not praise myself too much :-).

I will only note that its main advantage, as with FvwmKb - is an individual state for each window. But unlike FvwmKb - it works with any window manager.

Drawback - a rather "ascetic" appearance. Layout selection is performed simply by cycling through "icons", rather than using a "menu".

