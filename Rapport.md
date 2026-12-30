1. Problemet är att det finns inget program eller individ i företaget som kollar igenom vart inloggningar sker ifrån samt hur många försök dem använde för att ta sig in vilket lämnar en lucka i säkerheten som dåliga aktörer kan uttnyttja.

2. I min planering ut gick jag ifrån att mitt verktyg ska bara uppfylla 2 uppdrag de var att efter de skannar en JSON fil så ska mina 2 uppdrag som jag omvandla till funktioner se över vilken ip och hur många försök den ipn haft, når de 4 eller över så ska en warning ges, lyckas en inloggning så ska en kritisk alert ges ut med Tillsägelse att redogöra den loggen.

3. De viktigaste delarna inom programmet är 2 funktioner så utför själva arbetet de är check_success_after_threshold som över ser om en ip address med 4 inloggnings försök eller över lyckats logga in,

check_attempt_threshold denna funktion kollar då igenom json efter ip address samt dens failed försök och success medans den också ger ut error om status inte är success eller failed, Detta är då första funktionen som jobbar.

Tillsammans Så utför första funktionen check_attempt_threshold min koll på antal accepterad inloggningsmängd Därefter kommer check_success_after_threshold och kollar efter om någon ip address lyckats ta sig in med 4 eller mer inloggningsförsök.

Jag delade upp dem på detta sätt för att lättare övervaka min kod så om jag vill utföra ändringar inom min kod så är det lättare om de är i sina egna funktioner samt att andra som vill läsa min kod har det lättare att följa det som sker i koden.

4. Varje regel kollar 1 sak var och utger larm efter dessa, Första regeln kollar efter 4 eller mer inloggningsförsök från en ip address och utger en "warning" alert för misstänksam inloggningsbeteende därefter utger min andra regel en "kritisk" varning om de lyckats logga in med 4 eller mer inloggnings försök från samma ip address.

5. Jag följde de 6 tester som bads av mig vilket 3 av dem befinner sig i koden, för att börja med dem i koden så utförde första Assert testet om avgränsning vid 4 ska utge en varning vilket funkar, Assert 2 kollar om ett lyckat försök med inloggnings försök med 4 utger en kritisk varning vilket skedde, samt sista assert kollar om inloggnings försök under 4 räknas med i min funktion vilket den ej gör.

Andra tester som utfördes var inloggningsförsök samt flera ip addresser över gränsen var hanterade på korrekt sätt vilket det var, Borttagandet av nyckel paret ip-adress i json som skapade JSON.decoder error då en ip address ej fanns vilket krasha hela programmet samt testade jag att hela programmet fungerade som det skulle med minimaliskt ändring.

6. Jag använde mig utav Copilot som kom med VS code, den hjälpte till att skriva koden dock inte med så bra drag så jag själv behövde korrigera mycket mer än vad jag tänkt mig. Jag granskade svaren utifrån vad jag behövde för uppgiften vilke var antal mängd kod rader, extra tillagda moduler från olika biblotek m.m. detta visas i min första iteration av verktyget, jag kontrollerade att min kod uppfyllde mina 2 regler jag ville ha samt att inget extra fluff eller tillägg som absolut inte behövdes lades till av Ai. Jag var mer som en artitekt av en byggnad och min AI var min byggare om mankan säga det så.

7. Jag använde git för att hålla en versions koll på hur mitt program byggdes fram och hur jag sedan utvecklade mitt verktyg framåt detta lades i en repository på min github. Dock verkar vissa av mina commits inte hängt med i min push vet ej hur jag ska fixa det. https://github.com/timmy-cloudenjoyer/Login_Monitor

8. Jag har lärt mig att det finns otroligt mycket fel som kan bli hittat i en simpel kod gällande från att rätt datatyp inte kommer med eller att man hela tiden måste översee sin kod som den kan hantera olika situationer. Lärde mig också att Github inte tar emot alla commits jag gjort och jag vet ej hur jag får tillbaka min gamla kod jag ändrade ifrån.

jag skulle vilja förbättra hur jag förstår python kod så jag kan lättare förklara för en AI eller människa hur jag tänker när jag bygger min kod från grunden upp för jag har det i huvudet men att direkt förklara hur jag vill ha det blir svårare.

Ett riktigt företag bör använda detta om de vill övervaka antalet inloggningar samt vilken ip addresser de kommer ifrån med regler hur de ska hanteras dock skulle jag föreslå ett mer avancerat verktyg med bättre hanterade av olika situationer.