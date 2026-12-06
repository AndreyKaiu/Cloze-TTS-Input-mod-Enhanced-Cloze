# Cloze-TTS-Input-mod-Enhanced-Cloze
A modification of the "Enhanced Cloze" add-on that adds input and voice-over capabilities using TTS.

First, read everything on the add-on page ["Enhanced Cloze (for Anki 2.1)"](https://ankiweb.net/shared/info/1990296174)

The add-on was tested in Anki version 26.09.4 (QT6) on Windows 10. It was also verified in the web version (ankiuser.net — where the site itself undergoes slight changes for the dark theme) and in the AnkiDroid app. Its appearance was checked in both light and dark themes.

You can quickly test it in HTML format here: [andreykaiu.github.io/Cloze-TTS-Input-mod-Enhanced-Cloze](https://andreykaiu.github.io/Cloze-TTS-Input-mod-Enhanced-Cloze/)

The cards from the examples above look like this:

<img width="896" height="901" alt="1" src="https://github.com/user-attachments/assets/d48a09c5-00ea-40b9-b43f-a0ef19b41ff9" />

<img width="1327" height="896" alt="2" src="https://github.com/user-attachments/assets/cdba6bf1-13df-4916-8483-2e66e79ba2af" />

The language displayed on the card depends on your browser's preferred language setting. Hover your mouse cursor over the buttons and wait a moment for a tooltip to appear.

You'll be shown a text with "close" fields for entering text (click in the middle) or opening it (click on the edges). A title or number may be displayed at the top to make it clear what you're studying. If a link to a source is provided, clicking on the title will open the website or PDF file on the relevant page. To avoid distractions from studying, the title and information below are grayed out.

At the bottom of each card, you can find a brief summary in various languages. Yes, I know it’s quite long—but I wanted to cover the most important points, so please forgive me. 

Starting with version 1.17, many changes have been introduced:

- The ability to save your flashcard as an HTML file (ideally via the ankiuser.net website) so it can be shared with someone who doesn’t use Anki. This allows others to study your flashcard while also serving as a way to promote Anki itself.
- The option to set various goals—ranging from simple to complex—lets you tailor the flashcard to your current stage of study.
- The ability to temporarily hide specific parts of an image, similar to how you might mask text (simply select an image—along with any surrounding text—and click the button provided by the ["Simple Image Occlusion"](https://ankiweb.net/shared/info/675107747) add-on).

**See below for a description of what was included in previous versions:**

The buttons at the very bottom serve the following purposes: Read the entire test or a marked section of the text aloud at a set speed and in a set TTS language; enable or disable TTS; clear all input fields; enable or disable text input mode; and close all "close" fields (so you can retest your knowledge).

Each input field has a button that allows you to quickly clear the field (type or speak again).

<img width="480" alt="2" src="https://github.com/user-attachments/assets/292db52f-bd74-4510-8750-94daedb55782" />

The image above shows that text has been entered into one field, and it's green with a green border, indicating it's completely correct. In another field, purple indicates that the text was entered using the hint (press the space bar), and then the red characters indicate that they're incorrect and need to be corrected. In the third field, arrows indicate that clicking on these areas will expand the field to the same size as the field below. This third field is being entered correctly, so it's black for now.

**Important!** It's important to use the spacebar hint correctly. Before you press the spacebar, try to remember what character might be there. Even if you don't know the whole word, don't rush to press the spacebar; instead, press it slowly and try to guess. By doing this, you're essentially using the same principle as in the "cloze" type, but for each character. This will help you memorize the text faster.

<img width="480" alt="3" src="https://github.com/user-attachments/assets/816e3850-8482-4c52-8a1e-1a512b126015" />

The image above shows that if you prefer a particular section of text, a floating panel appears with buttons where you can speak the text, copy it, translate it, search for it in Google, use Google's AI as a translator, and close the panel. This panel is very useful for language learning, as it's often important to speak a text section by section and get a translation.

The settings for this add-on can be found in the Anki program menu: «Tools -> Cloze TTS-Input -> Config».

<img width="480" alt="4" src="https://github.com/user-attachments/assets/10e36dde-54fa-486d-ac02-1796f9ea3bf4" />

This add-on's settings are located in a separate tab. You can disable the floating toolbar if it bothers you. Disabling TTS and text input is more useful in AnkiDroid, as it only remembers settings for the current session (in Anki itself and on the website, your preferences are remembered for the current device).

This add-on can be similar to the standard "Enhanced Cloze" at any time, but if a particular map requires careful text entry, it can be quickly toggled using the buttons below. Opening a "Cloze" field is only announced if TTS is enabled. If both are disabled, only the "Hide all" button remains available, which is useful when there are many fields or when you're using AnkiDroid and therefore can't access keyboard hotkeys.

**Added since version 1.15, date: 2026-08-02**

They asked to display the text in the center.

<img width="1027" height="255" alt="image" src="https://github.com/user-attachments/assets/812f2854-e205-4fa4-968e-105cba2c367e" />

However, if there's more text after that, everything will be left-aligned.

<img width="1007" height="320" alt="image" src="https://github.com/user-attachments/assets/ed0dd894-79a0-41f7-bf79-5cbc76486887" />

The card width is limited to 640 pixels. This is done for ease of reading on very wide screens. You can change this parameter in CSS, like others:

```
.card {
    --bg-card: #bfbfbf; 
    --bg-card-box: #effff9;
    --bg-card-content: white;
    --bg-controls: #9d9d9d; 
    --color-font: black;
    --card-box-max-width: 640px; /* maximum card width */
```

The card will now have a hint indicating which side it is. The back side is also circled to make sure you don't forget.

<img width="996" height="297" alt="image" src="https://github.com/user-attachments/assets/144499dc-cc92-45f7-bff1-5598cd66f0c2" />

Some useful information about the card will be displayed at the top center in Anki and Ankidroid (but not on ankiuser.net).

The front of the card will no longer display information fields; everything will be displayed on the back.

If an image is hidden, it can be revealed like text. Large images may display a button allowing you to enlarge the image (maximum 1920 pixels).

<img width="980" height="813" alt="image" src="https://github.com/user-attachments/assets/d0e85633-945b-4233-9d7b-95ab800ee067" />

A new "tts↤" button has been added that will play backwards with repeats. This means it will repeat the last word twice, then the next two words twice, and so on (for a total of five words). If there are many words, it may repeat two or even three words at a time. Pimsleur has a similar method, and there's an interesting add-on that helps with practicing and editing audio using the same method ( [link:](https://ankiweb.net/shared/info/1197817101) )

A new "[🔇]" button has been added, which is usually disabled at the beginning because it's rarely needed. It also allows you to announce the field when closing it.

When creating or updating a card type, a 0.5-second silent file will be saved: "_05s.mp3." This file is necessary to both pause the card at the beginning (the Bluetooth headphone signal delay is typically 0.3 seconds) and to allow the ability to pause any sounds on the card by pressing the "⏹" button.

Some button names have been shortened to fit onto the Android screen for greater convenience.

**Added since version 1.16, date: 2026-08-03**

They finally asked to move the AI ​​settings to a separate tab. This is for those who want to customize things.

<img width="779" height="779" alt="image" src="https://github.com/user-attachments/assets/79a59379-3113-4ad5-b060-5e0b9a40ab37" />

Fixed a bug with updating fields.

**Added since version 1.17, date: 2026-11-29**

The settings for this add-on could previously be found under "Tools" -> "Cloze TTS-Input". Since translations into several languages ​​(11 in total) are now available, the name might appear slightly different—though "Cloze TTS-Input" itself should still be present.

The button design has been slightly updated. A "👂" button has been added, allowing you to identify a word by listening to it. Other buttons have been included that not only hide or expand the `[]` block, but—when long-pressed—can also hide the surrounding text, making it easier to test your recall of the entire piece of information. A dedicated settings button has also been added, housing a number of additional configuration options.

You can hide specific parts of any image on a card by installing the ["Simple Image Occlusion"](https://ankiweb.net/shared/info/675107747) add-on. Simply select the image—along with some text before and after it—and click the "Simple Image Occlusion" button. If there is no text near the image, place it between two hyphens ("-") as a temporary measure; this helps prevent errors when inserting the image back into the card after you have finished editing it with the add-on. Each image will be wrapped in a `<div class="sio-image-container">` tag, and the image itself will be assigned the class `sio-image` (i.e., `<img class="sio-image"`). While you don’t necessarily need to interact with the HTML code, having some knowledge of HTML is helpful for troubleshooting if a card doesn't display as expected. For easier management of fields containing large amounts of text, I created an add-on called ["Browser search result highlighter - mod kaiu 2026"](https://ankiweb.net/shared/info/81853892) —I recommend giving it a try.

Since a "Cloze TTS-Input" note may contain hidden text segments with different languages ​​for text-to-speech (TTS) playback, a feature has been added to the prompt settings that allows you to specify both the language and the playback speed. Adjusting the speed is useful because you might prefer to listen to your native language at a faster pace, while a foreign language may sometimes need to be slowed down. Example: "::$ru07 hint" — Russian TTS at a speed of 0.7. Following the "$" symbol, you can specify a two-character language code (ar, bg, br, cn, de, es, fr, gb, it, jp, kr, pl, pt, ro, ru, tr, uk, us), optionally followed by two characters representing the speed. For instance, specifying the speed as "20" actually corresponds to a speed of "2.0".

Please excuse any potential errors. I cannot guarantee that everything will work perfectly. I could have released this version three weeks ago, but there are always bugs to fix and improvements to be made. I haven’t documented every single detail—for instance, I added an animation for when it opens, but I didn’t mention it here. It’s not a major feature, but some might enjoy it, so feel free to try it out and see for yourself.

Don’t be afraid to ask questions if you can’t find something or don’t understand a part of the user manual (which is included on the card itself). It’s possible that someone else will see your question, which might save them from having to send me the same inquiry via email.

**Added since version 1.18, date: 2026-12-06**

Fixed an issue where text would be hidden if it was wrapped in a block-level element such as 'div', 'p', or certain others.



#### ATTENTION!
If you previously installed this addon, then go to the menu "Tools" -> "Cloze TTS-Input" and click on the "Reset" item

If a card freezes, duplicates may appear later. So either check the number of cards in your deck or simply periodically click "Tools" -> "Check Database"

If you use sounds in the "Content" field, the autoplay will repeat three times (this cannot be changed at this time). If you don't want the sound to repeat three times, place the sound files in the "Front Extra" field (the field is shown below).

#### HELP AND SUPPORT

**Please do not use reviews for bug reports or support requests.**<br>
**And be sure to like,** as your support is always needed. Thank you.
I don't get notified of your reviews, and properly troubleshooting an issue through them is nearly impossible. Instead, please either use the [issue tracker (preferred),](https://github.com/AndreyKaiu/Cloze-TTS-Input-mod-Enhanced-Cloze/issues) add-on [support forums](https://forums.ankiweb.net/t/advanced-browser-mod-kaiu-2026-official-support/68382), or just message me at [andreykaiu@gmail.com.](mailto:andreykaiu@gmail.com) Constructive feedback and suggestions are always welcome!


#### VERSIONS
- 1.18, date: 2026-12-06. Fixed an issue where text would be hidden if it was wrapped in a block-level element such as 'div', 'p', or certain others.
- 1.17, date: 2026-11-29. Many changes in both the design and the method of study.
- 1.16, date: 2026-08-02. AI settings in a separate tab.
- 1.15, date: 2026-08-02. The design has been updated. The ability to voice a field before opening it has been added. The ability to voice a TTS in reverse, repeating twice (a method for better memorization) has been added. Image viewing is now possible in larger sizes.
- 1.14, date: 2026-07-15. First release. The number is from the modified addon.


=========================

**See my other addons and decks here:** [https://ankiweb.net/shared/by-author/1188253433](https://ankiweb.net/shared/by-author/1188253433) 

=========================
















