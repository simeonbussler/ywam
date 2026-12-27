# Korrektur zu den freien Fragen. Je Frage eine Liste (Stelle, wörtlicher Ausschnitt aus genau dieser Stelle).
# build.py prüft, dass jeder Ausschnitt im Vers steht. Keine eigenen Formulierungen.
CHECK = {
"gott": [
 [("*Johannes 14:9","wer mich gesehen hat, der hat den Vater gesehen"),("2. Mose 34:6","barmherzig und gnädig ist, langsam zum Zorn"),("Kolosser 1:15-16","alles ist durch ihn und für ihn geschaffen")],
 [("*Johannes 15:9","so liebe ich euch; bleibet in meiner Liebe"),("Römer 5:8","als wir noch Sünder waren"),("Römer 8:38-39","uns zu scheiden vermag von der Liebe Gottes")],
 [("1. Petrus 5:7","Alle eure Sorge werfet auf ihn"),("*Matthäus 6:34","nicht sorgen um den andern Morgen"),("Sprüche 3:5-6","verlaß dich nicht auf deinen Verstand")]],
"identitaet": [
 [("Johannes 1:12","Gottes Kinder"),("2. Korinther 5:17","eine neue Kreatur"),("*Johannes 15:15","euch aber habe ich Freunde genannt")],
 [("Epheser 2:8-10","nicht aus Werken, damit niemand sich rühme"),("*Johannes 15:5","getrennt von mir könnt ihr nichts tun"),("*Matthäus 11:28","so will ich euch erquicken")],
 [("*Matthäus 6:14-15","wenn ihr den Menschen ihre Fehler vergebet"),("1. Johannes 1:9","wenn wir aber unsere Sünden bekennen"),("*Matthäus 5:23-24","gehe zuvor hin und versöhne dich mit deinem Bruder")]],
"gebet": [
 [("*Matthäus 6:9-10","Dein Wille geschehe"),("*Matthäus 6:11-13","vergib uns unsere Schulden, wie auch wir vergeben unsern Schuldnern"),("*Matthäus 6:6","bete zu deinem Vater im Verborgenen")],
 [("Markus 1:35","ging hinaus an einen einsamen Ort und betete"),("*Matthäus 6:6","geh in dein Kämmerlein und schließ deine Türe zu"),("Psalmen 1:2","in seinem Gesetze forscht Tag und Nacht")],
 [("2. Timotheus 3:16-17","nützlich zur Belehrung"),("Jakobus 1:22","Täter des Wortes und nicht Hörer allein"),("*Matthäus 7:24","diese meine Worte hört und sie tut")]],
"stimme": [
 [("*Johannes 10:27","Meine Schafe hören meine Stimme"),("1. Thessalonicher 5:21","prüfet aber alles"),("1. Johannes 4:1","prüfet die Geister, ob sie von Gott sind")],
 [("Psalmen 119:105","Dein Wort ist meines Fußes Leuchte"),("Jakobus 1:5","so erbitte er sie von Gott"),("Sprüche 15:22","wo aber viele Ratgeber sind"),("Kolosser 3:15","der Friede Christi herrsche in euren Herzen")],
 [("*Matthäus 28:20","ich bin bei euch alle Tage"),("Hebräer 13:5","Ich will dich nicht verlassen noch versäumen"),("Römer 8:28","alles zum Besten mitwirkt")]],
"kampf": [
 [("Epheser 6:11","Ziehet die ganze Waffenrüstung Gottes an"),("Epheser 6:14-15","umgürtet mit Wahrheit"),("Epheser 6:16-17","das Schwert des Geistes, nämlich das Wort Gottes")],
 [("*Johannes 8:31-32","die Wahrheit wird euch frei machen"),("*Matthäus 4:4","Es steht geschrieben"),("2. Korinther 10:5","jeden Gedanken gefangennehmen zum Gehorsam gegen Christus")],
 [("1. Timotheus 2:1","Fürbitten und Danksagungen für alle Menschen"),("Epheser 6:18","betet jederzeit im Geist"),("*Matthäus 5:44","bittet für die, so euch beleidigen und verfolgen")]],
"beziehungen": [
 [("*Johannes 13:34","wie ich euch geliebt habe, auch ihr einander liebet"),("*Matthäus 5:44","Liebet eure Feinde"),("1. Johannes 3:18","in der Tat und Wahrheit")],
 [("*Matthäus 7:5","ziehe zuerst den Balken aus deinem Auge"),("*Matthäus 18:15","weise ihn zurecht unter vier Augen"),("Epheser 4:26","die Sonne gehe nicht unter über eurem Zorn")],
 [("Sprüche 27:17","Eisen schärft Eisen"),("Prediger 4:9-10","so hilft der eine dem andern auf"),("Hebräer 10:24-25","uns gegenseitig anzuspornen zur Liebe und zu guten Werken")]],
"mission": [
 [("Johannes 9:25","ich blind war und jetzt sehend bin"),("*Markus 5:19","wie Großes der Herr an dir getan"),("1. Petrus 3:15","allezeit bereit zur Verantwortung")],
 [("Römer 3:23","Alle haben gesündigt"),("Römer 6:23","die Gnadengabe Gottes ist das ewige Leben"),("1. Korinther 15:3-4","Christus für unsre Sünden gestorben ist"),("Johannes 3:16","damit jeder, der an ihn glaubt, nicht verloren gehe")],
 [("*Matthäus 9:37-38","bittet den Herrn der Ernte"),("Kolosser 4:3","damit Gott uns eine Tür öffne für das Wort"),("*Matthäus 5:16","daß sie eure guten Werke sehen")]],
"outreach": [
 [("Apostelgeschichte 2:42","in der Lehre der Apostel und in der Gemeinschaft und im Brotbrechen und im Gebet"),("*Johannes 8:31","Wenn ihr in meinem Worte bleibet"),("*Markus 10:45","um zu dienen")],
 [("Jakobus 5:16","bekennet denn einander die Sünden und betet füreinander"),("Hebräer 3:13","ermahnet einander jeden Tag"),("Hebräer 10:24","lasset uns aufeinander achten")],
 [("Hebräer 11:8","ohne zu wissen, wohin er komme"),("Josua 1:9","der HERR, dein Gott, ist mit dir überall, wohin du gehst"),("Jesaja 41:10","fürchte dich nicht; denn ich bin mit dir"),("*Matthäus 28:20","ich bin bei euch alle Tage")]],
}
