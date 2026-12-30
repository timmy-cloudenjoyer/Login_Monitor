1. Problemet är att det finns inget program eller individ i företaget som kollar igenom vart inloggningar sker ifrån samt hur många försök dem använde för att ta sig in vilket lämnar en lucka i säkerheten som dåliga aktörer kan uttnyttja.

2. I min planering ut gick jag ifrån att mitt verktyg ska bara uppfylla 2 uppdrag de var att efter de skannar en JSON fil så ska mina 2 uppdrag som jag omvandla till funktioner se över vilken ip och hur många försök den ipn haft, når de 4 eller över så ska en warning ges, lyckas en inloggning så ska en kritisk alert ges ut med Tillsägelse att redogöra den loggen.

3. De viktigaste delarna inom programmet är 2 funktioner så utför själva arbetet de är check_success_after_threshold som över ser om en ip address med 4 inloggnings försök eller över lyckats logga in,

check_attempt_threshold denna funktion kollar då igenom json efter ip address samt dens failed försök och success medans den också ger ut error om status inte är success eller failed, Detta är då första funktionen som jobbar.

Tillsammans Så utför första funktionen check_attempt_threshold min koll på antal accepterad inloggningsmängd Därefter kommer check_success_after_threshold och kollar efter om någon ip address lyckats ta sig in med 4 eller mer inloggningsförsök.

Jag delade upp dem på detta sätt för att lättare övervaka min kod så om jag vill utföra ändringar inom min kod så är det lättare om de är i sina egna funktioner samt att andra som vill läsa min kod har det lättare att följa det som sker i koden.

4. Varje regel kollar 1 sak var och utger larm efter dessa, Första regeln kollar efter 4 eller mer inloggningsförsök från en ip address och utger en "warning" alert för misstänksam inloggningsbeteende därefter utger min andra regel en "kritisk" varning om de lyckats logga in med 4 eller mer inloggnings försök från samma ip address.