from database import engine, Base, SessionLocal
from models import Book, Policy, Orders, OrderItem

# title, author, genre, price (USD), stock, description
BOOKS = [
    ("Dune", "Frank Herbert", "Science Fiction", 18.99, 14,
     "Epic desert-planet saga of politics, ecology and prophecy on the planet Arrakis."),
    ("Emma", "Jane Austen", "Classic Fiction", 9.50, 22,
     "A witty novel about a clever young woman who meddles in the romances of her neighbors."),
    ("The Hobbit", "J.R.R. Tolkien", "Fantasy", 12.99, 0,
     "Bilbo Baggins is swept into an adventure to reclaim a dwarf kingdom from a dragon."),
    ("Sapiens", "Yuval Noah Harari", "Nonfiction", 16.75, 8,
     "A sweeping history of humankind, from early Homo sapiens to the modern age."),
    ("1984", "George Orwell", "Dystopian", 10.25, 0,
     "A chilling portrait of a totalitarian state that watches and controls every citizen."),
    ("The Silent Patient", "Alex Michaelides", "Thriller", 13.40, 6,
     "A woman shoots her husband and then never speaks again; a psychotherapist tries to find out why."),
    ("Project Hail Mary", "Andy Weir", "Science Fiction", 17.99, 0,
     "A lone astronaut must save Earth from an extinction-level threat with the help of an unlikely ally."),
    ("Pride and Prejudice", "Jane Austen", "Classic Fiction", 9.99, 11,
     "Elizabeth Bennet navigates class, family pressure and her first impressions of Mr. Darcy."),
    ("The Name of the Wind", "Patrick Rothfuss", "Fantasy", 15.50, 5,
     "A gifted young man recounts how he became the legendary figure known as Kvothe."),
    ("Atomic Habits", "James Clear", "Self-Help", 14.20, 19,
     "A practical guide to building good habits and breaking bad ones through small daily changes."),
    ("Gone Girl", "Gillian Flynn", "Thriller", 11.80, 3,
     "When his wife disappears on their anniversary, a man becomes the prime suspect."),
    ("A Brief History of Time", "Stephen Hawking", "Science", 13.60, 0,
     "An accessible tour of cosmology covering black holes, the Big Bang and the nature of time."),

    # --- 1. FANTASY (10) ---
    ("Fourth Wing", "Rebecca Yarros", "Fantasy", 18.99, 15,
     "Twenty-year-old Violet Sorrengail expected to enter the Scribe Quadrant and live a quiet life among books and history, until her commanding general mother orders her to join hundreds of candidates striving to become the elite of Navarre: dragon riders. Smaller and more fragile than her peers, Violet faces lethal physical trials, ruthless classmates willing to kill to reduce the competition, and dragons that incinerate unworthy riders, all while guarding a secret about her presumed-dead brother and navigating a volatile alliance with wing leader Xaden Riorson."),
    ("The Poppy War", "R.F. Kuang", "Fantasy", 16.50, 9,
     "When Rin, a dark-skinned war orphan raised by foster parents in a rural southern province, aces the empire-wide Keju examination, she shocks everyone by winning admission to Sinegard, the most elite military academy in the Nikan Empire. Targeted for her humble background and gender by privileged classmates, she turns to an eccentric, seemingly mad martial arts master who awakens her dormant shamanic powers—just as the neighboring Federation of Mugen launches a brutal invasion that forces Rin to choose between her humanity and catastrophic divine vengeance."),
    ("A Court of Thorns and Roses", "Sarah J. Maas", "Fantasy", 14.99, 24,
     "When nineteen-year-old huntress Feyre Archeron kills a massive wolf in the frozen woods to keep her impoverished family from starving, a terrifying beast-like creature arrives at her cottage demanding retribution under an ancient treaty. Dragged across the magical wall into the treacherous faerie realm of Prythian, Feyre discovers her captor is Tamlin, an immortal High Lord whose court is trapped under a mysterious blight—and as her hostility gives way to passion, she must solve a cruel riddle to save both Prythian and the human world."),
    ("The Way of Kings", "Brandon Sanderson", "Fantasy", 21.99, 7,
     "On the storm-wracked world of Roshar, where magic is powered by glowing gemstones and knights once wielded mystical Shardblades, a war of vengeance rages across the Shattered Plains. Dalinar Kholin, a respected highprince plagued by vivid visions of the past, struggles to unite his fractured kingdom; Kaladin, a former surgeon turned slave, fights to keep his fellow bridge-crewmen alive on the front lines; and Shallan Davar, a desperate young scholar, plots to steal a priceless magical artifact from Dalinar's brilliant niece to save her ruined family."),
    ("The Priory of the Orange Tree", "Samantha Shannon", "Fantasy", 19.50, 5,
     "Across a divided world separated by oceans and centuries of religious hostility, an ancient evil is stirring as the Nameless One, a fire-breathing dragon of immense power, prepares to rise again. In the West, Queen Sabran the Ninth must conceive an heir to protect her realm, unaware that her newly appointed lady-in-waiting Ead is a secret mage from a hidden sisterhood sworn to guard her; meanwhile, in the East, dragon rider Tané makes a fateful choice that threatens to unravel the fragile peace between nations."),
    ("The House in the Cerulean Sea", "TJ Klune", "Fantasy", 15.25, 18,
     "Linus Baker is a quiet, by-the-book caseworker for the Department in Charge of Magical Youth who lives a solitary life with his cat and strictly enforces government regulations. Summoned by Extremely Upper Management, he is sent on a classified month-long assignment to Marsyas Island Orphanage to determine whether six extraordinarily dangerous magical children—including a gnome, a wyvern, a forest sprite, and the six-year-old Antichrist—pose a threat to society, only to find himself charmed by the children and their enigmatic caretaker, Arthur Parnassus."),
    ("Babel", "R.F. Kuang", "Fantasy", 17.99, 11,
     "Orphaned by a cholera outbreak in 1820s Canton, Robin Swift is rescued by the mysterious Professor Lovell and brought to London, where he spends years studying Latin, Ancient Greek, and Chinese to prepare for Oxford University's Royal Institute of Translation. Known as Babel, the tower is the center of the world's silver-working magic, which harnesses lost meanings between translated words to power the British Empire's economy and navy—forcing Robin to confront whether he can reform the institution from within or must join the shadowy Hermes Society to bring it down."),
    ("The Lies of Locke Lamora", "Scott Lynch", "Fantasy", 14.50, 0,
     "In the island city of Camorr, built atop the indestructible glass ruins of an ancient civilization, orphaned master thief Locke Lamora leads the Gentlemen Bastards, a small gang of con artists who stage elaborate theatrical swindles against the city's wealthiest nobles. Operating in defiance of an unspoken underworld truce that forbids robbing the aristocracy, Locke's crew finds their biggest heist derailed when a ruthless, mysterious figure known as the Gray King begins murdering Camorr's crime bosses and draws Locke into a deadly political coup."),
    ("Mistborn: The Final Empire", "Brandon Sanderson", "Fantasy", 13.99, 14,
     "For a thousand years, ash has fallen from the sky and the immortal Lord Ruler has reigned over the Final Empire with absolute terror, subjugating the enslaved skaa peasantry beneath a decadent nobility. When Vin, a wary half-skaa street urchin with rare, untapped Allomantic powers fueled by ingesting metals, is recruited by Kelsier—a charismatic rebel survivor of the empire's deadliest prison—she learns to master her abilities and joins an audacious crew plotting to rob the imperial treasury and overthrow a god."),
    ("Circe", "Madeline Miller", "Fantasy", 15.99, 20,
     "Born in the gleaming halls of the sun god Helios, the nymph Circe lacks the dazzling beauty and commanding powers of her divine siblings, leaving her scorned by her family and drawn instead to the fragile world of mortals. After discovering her latent talent for pharmakeia—the forbidden craft of transforming herbs and potions into potent witchcraft—she is banished by Zeus to the deserted island of Aiaia, where she hones her magic, tames wild beasts, and crosses paths with iconic mythological figures including the Minotaur, Daedalus, Medea, and Odysseus."),

    # --- 2. SCIENCE FICTION (10) ---
    ("Three-Body Problem", "Cixin Liu", "Science Fiction", 16.99, 12,
     "Set against the turmoil of China's Cultural Revolution, a disillusioned astrophysicist working at a secret military radar base broadcasts a message into space that is intercepted by Trisolaris, an alien civilization struggling to survive in a chaotic three-sun star system. Four decades later, a nanotechnology researcher is drawn into a web of mysterious scientist suicides and a hyper-realistic virtual reality game, uncovering a divided human faction preparing to welcome the Trisolaran invasion fleet that will reach Earth in four centuries."),
    ("Red Rising", "Pierce Brown", "Science Fiction", 14.99, 16,
     "Darrow is a sixteen-year-old Red, a member of the lowest caste in a color-coded society who toils beneath the surface of Mars mining helium-3 to make the planet habitable for future generations. After his wife is executed and he discovers that humanity has actually lived on the lush, terraformed surface for centuries, Darrow is recruited by a rebel underground, surgically reshaped into a member of the ruling Gold elite, and sent to infiltrate their brutal military Institute to dismantle the empire from within."),
    ("Dark Matter", "Blake Crouch", "Science Fiction", 15.50, 8,
     "Walking home through Chicago after celebrating a friend's art gallery opening, physics professor Jason Dessen is abducted at gunpoint by a masked stranger, injected with a mysterious drug, and wakes up strapped to a gurney in a high-security laboratory. Greeted by strangers who celebrate his return, Jason discovers he has been pulled into an alternate reality where he never married his wife Daniela, never had his son Charlie, and instead achieved the impossible by building a quantum box capable of opening doorways into infinite parallel worlds."),
    ("The Martian", "Andy Weir", "Science Fiction", 14.25, 19,
     "Six days into becoming one of the first humans to walk on Mars, astronaut and mechanical engineer Mark Watney is struck by debris during a ferocious dust storm and left behind when his crew is forced to abort the mission, presuming him dead. Awakening alone with damaged communications gear and dwindling supplies, Watney draws on botany, chemistry, and relentless gallows humor to farm potatoes inside his habitat, manufacture water, and devise a way to contact NASA across millions of miles before the next mission arrives."),
    ("Children of Time", "Adrian Tchaikovsky", "Science Fiction", 16.75, 4,
     "As Earth collapses under ecological and political ruin, the last survivors of humanity board the ark ship Gilgamesh in search of a green world terraformed by their ancestors centuries earlier. Unbeknownst to the weary crew, the planet's original creator—scientist Avrana Kern, now uploaded into an orbiting satellite—released an uplifting nanovirus intended for monkeys that instead infected native jumping spiders, accelerating their evolution into a brilliant, technologically complex civilization determined to defend its home."),
    ("Neuromancer", "William Gibson", "Science Fiction", 12.99, 6,
     "Henry Dorsett Case was once the sharpest console cowboy in the virtual-reality data network known as the matrix, until he stole from an employer who retaliated by damaging his nervous system with a Russian mycotoxin, locking him out of cyberspace. Now hustling to survive in the neon-lit underworld of Chiba City, Japan, Case is recruited by a shadowy ex-military officer named Armitage and street-samurai bodyguard Molly Millions, who cure his nerves in exchange for executing a dangerous heist against an orbital artificial intelligence."),
    ("Klara and the Sun", "Kazuo Ishiguro", "Science Fiction", 15.99, 10,
     "From her vantage point near the front window of a city store, Klara, a solar-powered Artificial Friend with extraordinary observational sensitivity, carefully studies the emotions and behaviors of passing shoppers while waiting to be chosen by a human child. Eventually purchased by Josie, a bright but chronically ill teenager living in an isolated countryside home, Klara forms a fierce bond with her new companion and strikes a desperate bargain with the Sun—whom she views as a nourishing deity—to save Josie's life."),
    ("Hyperion", "Dan Simmons", "Science Fiction", 16.50, 0,
     "In the twenty-ninth century, as the Hegemony of Man braces for an interstellar war against the mutated Ousters, seven seemingly unrelated pilgrims are chosen to travel to the remote frontier world of Hyperion. Bound for the Time Tombs—massive megalithic structures moving backward through time and guarded by the Shrike, a towering metallic creature of blades and thorns—the travelers share their life stories on the journey, revealing how each of their fates is intertwined with the planet's dark mystery."),
    ("Recursion", "Blake Crouch", "Science Fiction", 14.80, 13,
     "NYPD detective Barry Sutton is investigating a baffling epidemic called False Memory Syndrome, a mysterious affliction that drives victims to despair by implanting vivid, complete memories of entire lives, marriages, and children they never actually experienced. His investigation intersects with neuroscientist Helena Smith, who invented a chair designed to preserve memories for Alzheimer's patients—only for her technology to be weaponized into a tool that repeatedly rewrites history and threatens to unravel the fabric of reality."),
    ("Foundation", "Isaac Asimov", "Science Fiction", 13.50, 9,
     "After twelve thousand years of stability, the sprawling Galactic Empire is rotting from within, and only mathematician Hari Seldon—creator of psychohistory, a statistical science capable of predicting the mass behavior of trillions of humans—foresees its inevitable collapse into thirty millennia of barbarism. To shorten the coming dark age to a single thousand years, Seldon establishes the Foundation, an isolated colony of scientists and encyclopedists at the edge of the galaxy who must outwit neighboring warlords through science and strategy."),

    # --- 3. THRILLER (10) ---
    ("The Housemaid", "Freida McFadden", "Thriller", 12.99, 28,
     "Desperate for a fresh start after serving ten years in prison and living out of her car, Millie Calloway accepts a live-in housekeeping job with the wealthy Winchester family on Long Island. Although grateful for the paycheck and a room of her own, Millie quickly notices disturbing red flags: Nina Winchester's mood swings turn violently manipulative, her handsome husband Andrew seems trapped in misery, and Millie's tiny attic bedroom door locks strictly from the outside."),
    ("Verity", "Colleen Hoover", "Thriller", 13.99, 21,
     "Struggling New York writer Lowen Ashleigh is on the brink of financial ruin when she accepts a lucrative offer from Jeremy Crawford to complete the remaining books in a bestselling thriller series written by his wife, Verity, who was left incapacitated after a tragic accident. Moving into the Crawfords' isolated Vermont estate to sort through Verity's office notes, Lowen uncovers an unfinished, bone-chilling autobiography filled with horrifying confessions about the family's past—and begins to suspect Verity's injuries aren't what they seem."),
    ("The Guest List", "Lucy Foley", "Thriller", 14.50, 11,
     "Friends and family gather on a remote, windswept island off the coast of Ireland to celebrate the lavish wedding of Julia, an ambitious online magazine publisher, and Will, a charismatic television survivalist. Between the bride's controlling perfectionism, the best man's intense fraternity loyalty, and a bridesmaid harboring a painful secret, old resentments boil over during the reception—until a fierce storm cuts off power and ferry access from the mainland, and one of the guests turns up dead."),
    ("Sharp Objects", "Gillian Flynn", "Thriller", 13.25, 7,
     "Fresh from a brief stay at a psychiatric hospital for years of self-harm, troubled Chicago crime reporter Camille Preaker is sent back to her suffocating hometown of Wind Gap, Missouri, to cover the brutal murders of two preteen girls. Forced to stay in her family's Victorian mansion, Camille must navigate the cold manipulation of her hypochondriac mother Adora and the unsettling behavior of her thirteen-year-old half-sister Amma while uncovering dark secrets linking the town's past to her own."),
    ("The Girl with the Dragon Tattoo", "Stieg Larsson", "Thriller", 15.99, 14,
     "Disgraced financial journalist Mikael Blomkvist is facing a prison sentence for libel when wealthy Swedish industrialist Henrik Vanger hires him to investigate the forty-year-old disappearance of his beloved niece Harriet from a secluded island estate. Blomkvist teams up with Lisbeth Salander, a brilliant, fiercely independent, tattooed young hacker with a photographic memory and a history of trauma, and together they unearth a trail of corporate corruption and brutal serial murders."),
    ("Behind Closed Doors", "B.A. Paris", "Thriller", 12.50, 5,
     "To everyone in their social circle, Jack and Grace Angel appear to be the ultimate power couple: he is a handsome, wealthy defense attorney who has never lost a domestic abuse case, and she is a charming, devoted homemaker who throws effortless dinner parties. Yet beneath the surface of their spotless marriage, friends begin to wonder why Grace never answers the phone, never goes out for coffee without Jack, has no email address, and has heavy shutters bolted onto her bedroom windows."),
    ("The Woman in the Window", "A.J. Finn", "Thriller", 13.80, 0,
     "Separated from her husband and young daughter after a traumatic event, child psychologist Anna Fox is confined to her New York City brownstone by severe agoraphobia, spending her days drinking wine, playing online chess, watching classic film noir, and spying on her neighbors. When the seemingly idyllic Russell family moves into the house across the park, Anna looks through her telephoto camera lens one night and witnesses a shocking act of violence—only to have everyone insist she imagined it."),
    ("None of This Is True", "Lisa Jewell", "Thriller", 15.99, 17,
     "While celebrating her forty-fifth birthday at a trendy London pub, popular podcaster Alix Summer crosses paths with Josie Fair, a mousy, unassuming woman celebrating her own forty-fifth birthday at the next table. Days later, Josie engineers a second meeting and persuades Alix to make her the subject of a new podcast series about reinvention, gradually worming her way into Alix's home and family while hiding dark, disturbing secrets about her own marriage and daughters."),
    ("Then She Was Gone", "Lisa Jewell", "Thriller", 13.40, 12,
     "Ten years after her bright, golden-girl fifteen-year-old daughter Ellie walked out the door to study at the library and vanished without a trace, Laurel Mack's marriage has collapsed and her life remains frozen in grief. Just as Laurel begins to rebuild by dating Floyd, a charming man she meets in a café, she is introduced to his nine-year-old daughter Poppy—and is shaken to her core when the little girl bears an uncanny physical resemblance to her missing Ellie."),
    ("The Thursday Murder Club", "Richard Osman", "Thriller", 14.99, 19,
     "In a peaceful, upscale retirement village nestled in the English countryside, four sharp-witted septuagenarians—a former spy, a retired nurse, a union activist, and a psychiatrist—meet every Thursday in the jigsaw room to investigate unsolved police cases for fun. When a shady local property developer turns up bludgeoned to death on their doorstep, the friends find themselves in the middle of their first live murder investigation, staying one step ahead of the local detectives."),

    # --- 4. ROMANCE (10) ---
    ("Book Lovers", "Emily Henry", "Romance", 13.99, 22,
     "Cutthroat New York literary agent Nora Stephens is the ultimate big-city shark who has watched multiple exes leave her for small-town girls, so she reluctantly agrees to spend August in Sunshine Falls, North Carolina, at her pregnant sister Libby's urging. Instead of small-town lumberjacks and cozy bakeries, Nora keeps running into Charlie Lastra, a brooding, sharp-tongued book editor from the city with whom she has a rocky professional history, sparking an unexpected connection as they work together on a manuscript."),
    ("The Love Hypothesis", "Ali Hazelwood", "Romance", 14.50, 16,
     "To convince her best friend Anh that she is completely over her ex-boyfriend and ready for Anh to date him, third-year Stanford biology PhD candidate Olive Smith panics in a lab hallway and impulsively kisses the first man she sees. That man turns out to be Dr. Adam Carlsen, a brilliant young professor notorious across the department for making grad students cry—who unexpectedly agrees to keep up the charade as her fake boyfriend to protect his own research funding."),
    ("Beach Read", "Emily Henry", "Romance", 13.50, 14,
     "January Andrews, a bestselling romance author whose faith in happily-ever-afters was shattered after discovering her late father's secret affair, moves into his Lake Michigan beach house broke and suffering from severe writer's block. Next door lives Augustus Everett, an acclaimed literary fiction writer—and January's old college rival—who is equally stuck, leading the two neighbors to strike a summer bet: he will write a romance novel, she will write the next Great American Novel, and they will take each other on field trips for inspiration."),
    ("People We Meet on Vacation", "Emily Henry", "Romance", 14.25, 19,
     "Wild, spontaneous travel writer Poppy Wright and quiet, khaki-wearing high school teacher Alex Nilsen have nothing in common, yet after sharing a chaotic college car ride home, they became inseparable best friends who took an extravagant summer vacation together every year for a decade. Following a mysterious fallout in Croatia that left them estranged for two years, an unfulfilled Poppy convinces Alex to take one last weeklong trip to Palm Springs in hopes of repairing their bond."),
    ("It Ends with Us", "Colleen Hoover", "Romance", 14.99, 25,
     "Lily Bloom moves to Boston after her abusive father's funeral determined to start fresh and open her own quirky flower shop, soon falling deeply for Ryle Kincaid, an ambitious, handsome neurosurgeon with a strict rule against committed relationships. Just as Ryle bends his own rules for Lily and their romance blossoms, her first love Atlas Corrigan—a boy she sheltered in high school—suddenly reappears, forcing Lily to confront painful truths about love, loyalty, and breaking generational cycles of abuse."),
    ("Red, White & Royal Blue", "Casey McQuiston", "Romance", 14.99, 11,
     "When America's charismatic First Son Alex Claremont-Diaz gets into a public scuffle with his longtime nemesis, Britain's reserved Prince Henry, at a royal wedding—toppling an expensive tiered cake in front of the press—their handlers intervene to avert an international PR disaster. Forced to stage a fake friendship on social media and at charity appearances, Alex and Henry discover that their bitter rivalry masks a deep mutual attraction that could upend both a presidential re-election campaign and the British monarchy."),
    ("The Seven Husbands of Evelyn Hugo", "Taylor Jenkins Reid", "Romance", 15.99, 30,
     "Aging and reclusive Old Hollywood movie icon Evelyn Hugo shocks the media by choosing Monique Grant, an unknown, struggling magazine reporter, to write her authorized biography—the first time she has ever spoken the truth about her glamorous, scandalous life. Over private sessions in her Manhattan apartment, Evelyn recounts her ruthless rise from Hell's Kitchen to 1950s cinema stardom, the calculated purpose behind each of her seven marriages, and the forbidden, lifelong love she hid from the public."),
    ("Outlander", "Diana Gabaldon", "Romance", 16.99, 8,
     "In 1945, former British Army combat nurse Claire Randall travels to the Scottish Highlands with her husband Frank for a second honeymoon to reconnect after years apart during World War II. While gathering medicinal plants near an ancient stone circle on Craigh na Dun, Claire touches a split stone and is hurled back in time to 1743 Scotland, where she is captured by Highlanders and forced to marry Jamie Fraser, a gallant young Scottish warrior, to protect herself from a sadistic English captain."),
    ("The Hating Game", "Sally Thorne", "Romance", 13.75, 9,
     "Sitting across from each other every day as executive assistants to the co-CEOs of a newly merged publishing house, warm-hearted, vintage-dress-wearing Lucy Hutton and cold, impeccably tailored Joshua Templeman wage an escalating war of passive-aggressive office games. Their daily battle of wills—from the Staring Game to the Mirror Game—reaches a fever pitch when both apply for the same managing director promotion, blurring the line between bitter hatred and undeniable attraction."),
    ("Happy Place", "Emily Henry", "Romance", 15.50, 17,
     "Harriet Kilpatrick and Wyn Connor were the effortless golden couple of their college friend group ever since they met ten years ago, until they quietly broke up five months ago and never told anyone. Unable to bear breaking their closest friends' hearts during what will be their final annual weeklong getaway at a Maine cottage before it is sold, Harriet and Wyn agree to share a bedroom and pretend they are still happily in love for seven excruciating days."),

    # --- 5. HISTORICAL FICTION (10) ---
    ("The Nightingale", "Kristin Hannah", "Historical Fiction", 15.99, 18,
     "In German-occupied France during World War II, two estranged sisters living in the Loire Valley must navigate the horrors of war along radically different paths. Quiet, cautious Vianne is forced to billet a polite yet dangerous Nazi captain inside her home while protecting her young daughter and Jewish friend, while impulsive, rebellious eighteen-year-old Isabelle joins the French Resistance and risks everything to guide downed Allied airmen across the Pyrenees Mountains to safety."),
    ("All the Light We Cannot See", "Anthony Doerr", "Historical Fiction", 16.50, 14,
     "As World War II engulfs Europe, the parallel lives of two extraordinary young people gradually converge on the walled French coastal citadel of Saint-Malo. Marie-Laure LeBlanc, a blind girl who flees occupied Paris with her museum-locksmith father carrying what may be a priceless, cursed diamond, crosses paths with Werner Pfennig, a brilliant German orphan recruited into an elite Nazi academy for his uncanny talent for building and tracking radios."),
    ("The Women", "Kristin Hannah", "Historical Fiction", 18.99, 23,
     "Raised in a conservative, wealthy California family where 'women can be heroes' is a foreign concept, sheltered twenty-year-old nursing student Frances 'Frankie' McGrath impulsively joins the Army Nurse Corps in 1965 to follow her brother to Vietnam. Overwhelmed at first by the chaos of frontline trauma medicine, Frankie finds lifelong sisterhood and purpose in the war zone—only to return home to a deeply divided, anti-war America that refuses to acknowledge women ever served."),
    ("Pachinko", "Min Jin Lee", "Historical Fiction", 16.99, 12,
     "Beginning in early twentieth-century Korea under harsh Japanese colonial rule, Sunja, the beloved teenage daughter of a crippled fisherman, falls for a wealthy, charismatic stranger—only to discover he is already married in Japan when she becomes pregnant. Refusing to live as a mistress, Sunja accepts a kind young minister's offer of marriage and moves to Osaka, launching a sweeping four-generation saga of an ethnic Korean family enduring poverty, war, and systemic discrimination in Japan."),
    ("The Book Thief", "Markus Zusak", "Historical Fiction", 13.99, 15,
     "Narrated by a weary, compassionate Death who is haunted by human cruelty, this story follows Liesel Meminger, a young foster girl living on Himmel Street outside Munich in Nazi Germany. Taught to read in the basement at midnight by her gentle accordion-playing foster father Hans, Liesel steals books from Nazi bonfires and the mayor's library, sharing the power of words with her neighbors during bombing raids and with Max, a Jewish fist-fighter hidden beneath their stairs."),
    ("A Gentleman in Moscow", "Amor Towles", "Historical Fiction", 15.50, 10,
     "In 1922, Count Alexander Rostov, an erudite, witty Russian aristocrat, is spared execution by a Bolshevik tribunal because of a revolutionary poem attributed to him in his youth, and is sentenced instead to spend the rest of his life inside the grand Hotel Metropol across from the Kremlin. Stripped of his suite and relocated to a cramped attic room, Rostov builds a rich, purposeful life within the hotel's walls—forming deep friendships, raising a young girl, and witnessing decades of Soviet history through the lobby doors."),
    ("Lessons in Chemistry", "Bonnie Garmus", "Historical Fiction", 16.99, 21,
     "In early 1960s California, brilliant research chemist Elizabeth Zott is systematically undermined by her all-male colleagues at Hastings Research Institute—save for lonely Nobel-nominated scientist Calvin Evans, who falls in love with her mind. Years later, as an unwed single mother pushed out of her lab, Elizabeth reluctantly accepts a job hosting Supper at Six, an afternoon cooking show where she treats cooking as serious chemistry and quietly inspires housewives to demand respect and change."),
    ("The Song of Achilles", "Madeline Miller", "Historical Fiction", 14.99, 16,
     "Exiled to the kingdom of Phthia after accidentally killing a noble boy, awkward young prince Patroclus catches the eye of Achilles, the radiant, half-divine heir to the throne and the greatest warrior of his generation. From their idyllic youth training in medicine and combat under the centaur Chiron on Mount Pelion to the ten-year siege of Troy, their deep, tender bond is tested by prophecy, wounded pride, and the devastating wrath of the gods."),
    ("Homegoing", "Yaa Gyasi", "Historical Fiction", 15.25, 7,
     "Born to different fathers in eighteenth-century Ghana, half-sisters Effia and Esi grow up unaware of each other's existence as their lives diverge across the Atlantic. Effia is married off to a British governor and lives in luxury in the upper quarters of Cape Coast Castle, while Esi is captured in a village raid, imprisoned in the castle's filthy dungeons directly beneath her sister, and shipped to America—launching eight generations of parallel family histories from the Gold Coast to Harlem."),
    ("Demon Copperhead", "Barbara Kingsolver", "Historical Fiction", 17.99, 13,
     "Set in the mountains of Lee County, Virginia, this modern reimagining of Charles Dickens's David Copperfield is narrated by Damon Fields, a copper-haired boy born in a single-wide trailer to a teenage single mother. Left to fend for himself after a tragedy, Demon survives abusive foster homes, backbreaking tobacco farm labor, high school football stardom, and a devastating injury that pulls him into the pharmaceutical opioid epidemic ravaging rural Appalachia."),

    # --- 6. LITERARY & CONTEMPORARY FICTION (10) ---
    ("Tomorrow, and Tomorrow, and Tomorrow", "Gabrielle Zevin", "Literary Fiction", 16.99, 20,
     "Spanning thirty years from 1990s Massachusetts to Los Angeles, childhood friends Sam Masur and Sadie Green—who first bonded over video games in a hospital game room—reunite by chance at a crowded Cambridge train station. Channeling their shared brilliance and trauma into designing Ichigo, a wildly successful indie video game, the two launch a blockbuster studio alongside Sam's charismatic roommate Marx, testing the boundaries of creative partnership, ambition, disability, and unspoken love."),
    ("The Midnight Library", "Matt Haig", "Literary Fiction", 14.99, 24,
     "Overwhelmed by grief, isolation, and a lifetime of perceived failures, thirty-five-year-old Nora Seed decides to end her life, only to awaken at midnight in an infinite library managed by Mrs. Elm, her kind childhood school librarian. Between life and death, each book on the shelves allows Nora to step into a parallel life where she made a different choice—becoming an Olympic swimmer, a glaciologist, a rock star, or a mother—forcing her to discover what truly makes a life worth living."),
    ("Normal People", "Sally Rooney", "Literary Fiction", 13.99, 15,
     "In a small town in western Ireland, Connell Waldron—a popular, handsome high school football star whose mother works as a cleaner—and Marianne Sheridan—a wealthy, fiercely intelligent, socially ostracized classmate—begin a secret physical relationship. Over the next four years at Trinity College Dublin, their social fortunes reverse while the two repeatedly circle back to one another, bound by an intense intellectual and emotional intimacy they struggle to articulate."),
    ("A Man Called Ove", "Fredrik Backman", "Literary Fiction", 14.50, 18,
     "Ove is a curmudgeonly, rigidly principled fifty-nine-year-old widower who inspects his Swedish townhouse neighborhood at dawn every morning, enforces parking rules with furious precision, and repeatedly tries to end his life so he can join his beloved late wife Sonja. His quiet plans are continually interrupted when Parvaneh, a pregnant, warm-hearted Iranian woman, and her clumsy husband move in next door, flatten Ove's mailbox, and draw him back into the messy world of the living."),
    ("Where the Crawdads Sing", "Delia Owens", "Literary Fiction", 15.99, 19,
     "Abandoned one by one by her mother, siblings, and alcoholic father in the coastal marshes of 1950s North Carolina, Kya Clark raises herself in isolation among the gulls, tides, and marsh grass, known to prejudiced townsfolk as the 'Marsh Girl.' Growing into a fiercely self-reliant naturalist who draws two very different young men from town into her orbit, Kya becomes the prime murder suspect when former local football star Chase Andrews is found dead at the base of a fire tower."),
    ("Eleanor Oliphant Is Completely Fine", "Gail Honeyman", "Literary Fiction", 14.25, 11,
     "Eleanor Oliphant lives a rigidly structured, isolated existence in Glasgow, working as a finance clerk, speaking with jarring literalness to coworkers, and spending every weekend alone with two bottles of vodka until Monday morning. When she and Raymond, a kind-hearted, unpolished IT guy from her office, rescue an elderly man named Sammy who collapses on the sidewalk, their unlikely friendship slowly cracks open Eleanor's defenses and helps her confront the horrific childhood trauma behind her scars."),
    ("The Kite Runner", "Khaled Hosseini", "Literary Fiction", 14.99, 13,
     "Growing up in a wealthy neighborhood of 1970s Kabul, privileged Pashtun boy Amir shares an inseparable childhood bond with Hassan, the loyal son of his father's Hazara servant, who never misses a kite during winter tournaments. When Amir witnesses a brutal assault against Hassan after a victorious kite race and flees out of cowardice, the guilt fractures their lives—driving Amir to seek redemption decades later when he returns from California to Taliban-ruled Afghanistan."),
    ("Little Fires Everywhere", "Celeste Ng", "Literary Fiction", 14.75, 9,
     "In the meticulously planned, progressive 1990s suburb of Shaker Heights, Ohio, rule-abiding journalist and mother Elena Richardson prides herself on following every social convention—until she rents a duplex to Mia Warren, an enigmatic traveling artist, and her teenage daughter Pearl. As Elena's four teenagers are drawn to Mia's unconventional freedom, a bitter local custody battle over a Chinese American baby divides the two women and threatens to burn down their carefully ordered lives."),
    ("Anxious People", "Fredrik Backman", "Literary Fiction", 15.50, 14,
     "On the day before New Year's Eve, a desperate, incompetent bank robber—who didn't realize the bank was cashless—flees a botched heist and accidentally takes a quirky group of strangers hostage during an apartment open house in a small Swedish town. After the hostages are mysteriously released and the robber vanishes into thin air, a father-and-son duo of bewildered local police officers conducts a series of hilarious, poignant interviews to figure out what happened inside."),
    ("The Alchemist", "Paulo Coelho", "Literary Fiction", 12.99, 27,
     "Guided by a recurring dream of treasure buried near the Egyptian pyramids, Santiago, a young Andalusian shepherd, sells his flock and sets out across the Strait of Gibraltar into the Sahara Desert in pursuit of his Personal Legend. Along his journey, he is robbed, works for a cautious crystal merchant, falls in love with a desert woman named Fatima, and meets a mysterious alchemist who teaches him how to listen to his heart and read the omens of the universe."),

    # --- 7. HORROR & GOTHIC (10) ---
    ("The Shining", "Stephen King", "Horror", 14.99, 16,
     "Hoping to save his faltering marriage, stay sober, and finish writing a play, former teacher Jack Torrance accepts a position as the off-season winter caretaker of the isolated Overlook Hotel high in the Colorado Rockies. When heavy blizzards cut the family off from the outside world, the hotel's malevolent supernatural history preys on Jack's fragile sanity while targeting his five-year-old son Danny, who possesses a powerful psychic gift known as 'the shining.'"),
    ("Mexican Gothic", "Silvia Moreno-Garcia", "Horror", 15.50, 12,
     "After her wealthy father receives a frantic, hallucinatory letter from her newlywed cousin begging for rescue from a mysterious illness, glamorous 1950s Mexico City socialite Noemí Taboada travels to High Place, an isolated, decaying English-style mansion in the misty Mexican countryside. Unwelcomed by the cold, eugenicist patriarch Howard Doyle and his menacing son, Noemí is drawn into horrifying dreams and uncovering the fungal, predatory secret keeping the family alive."),
    ("It", "Stephen King", "Horror", 18.99, 9,
     "In the quiet industrial town of Derry, Maine, seven outcast eleven-year-olds unite as the Losers' Club in the summer of 1958 after discovering that a wave of child murders is the work of an ancient, shape-shifting evil that often takes the form of Pennywise the Dancing Clown. Twenty-seven years later, after the friends have grown up and moved away, a fresh string of brutal killings forces them to return to Derry and honor a blood oath to destroy the creature once and for all."),
    ("The Haunting of Hill House", "Shirley Jackson", "Horror", 13.50, 8,
     "Seeking scientific evidence of the supernatural, occult scholar Dr. John Montague rents Hill House, an isolated, eighty-year-old Victorian mansion built with subtly off-kilter angles and a dark history of tragedy, inviting three strangers with brushes with the paranormal to join him. As inexplicable knocks, freezing cold spots, and terror escalate at night, the house's oppressive atmosphere closes in on fragile, lonely Eleanor Vance, blurring the line between ghosts and madness."),
    ("Dracula", "Bram Stoker", "Horror", 10.99, 15,
     "Constructed through journal entries, letters, telegrams, and newspaper clippings, this gothic classic begins when young English solicitor Jonathan Harker travels to a remote castle in the Carpathian Mountains to finalize a London real estate purchase for the aristocratic Count Dracula. Realizing too late that his host is an immortal, blood-drinking vampire, Harker escapes as Dracula sails to England—forcing Professor Abraham Van Helsing and a small band of allies to hunt the monster down."),
    ("Frankenstein", "Mary Shelley", "Horror", 9.99, 21,
     "Obsessed with conquering death and unlocking the spark of life through chemistry and galvanism, brilliant young Genevan scientist Victor Frankenstein assembles a towering, eight-foot-tall creature from stolen body parts in his university laboratory. Horrified by the grotesque appearance of his creation the moment it opens its eyes, Victor flees and abandons the intelligent, sensitive being—unleashing a tragic cycle of rejection, isolation, murder, and relentless vengeance across Europe to the Arctic ice."),
    ("Pet Sematary", "Stephen King", "Horror", 14.50, 11,
     "When Chicago doctor Louis Creed moves his wife and two young children to a rural Maine home bordering a busy logging highway, his elderly neighbor Jud Crandall shows him a makeshift pet cemetery in the woods behind their property. Beyond the deadfall lies an ancient Mi'kmaq burial ground tainted by a malevolent spirit—a cursed patch of earth that holds the power to bring the dead back to life, tempting a grief-stricken Louis to cross a line that can never be undone."),
    ("Tender Is the Flesh", "Agustina Bazterrica", "Horror", 14.99, 6,
     "In a dystopian near-future where a sudden, incurable virus has rendered all animal meat lethal to humans, governments around the world legalize the industrial breeding, slaughter, and consumption of human beings—euphemistically termed 'special meat.' Marcos Tejo, a numb, grieving manager at a leading processing plant, carries out his clinical duties in emotional isolation until a business associate gifts him a live, unblemished female specimen, forcing him to confront his own humanity."),
    ("The Only Good Indians", "Stephen Graham Jones", "Horror", 15.25, 7,
     "Ten years after four young Blackfeet men illegally hunted and slaughtered a herd of elk on an elders-only section of their Montana reservation just before Thanksgiving, a vengeful entity tied to that fateful hunt tracks them down into adulthood. Blending visceral slasher terror with Indigenous folklore and family life, the spirit infiltrates their homes, relationships, and local basketball games, forcing each man to confront guilt, tradition, and survival."),
    ("House of Leaves", "Mark Z. Danielewski", "Horror", 22.99, 4,
     "When Johnny Truant, a troubled young Los Angeles tattoo parlor apprentice, inherits a trunk filled with dense, sprawling academic footnotes written by a deceased blind old man named Zampanò, he becomes obsessed with the manuscript's subject: The Navidson Record. The documentary chronicles photojournalist Will Navidson and his family as they discover their new Virginia house measures a quarter-inch larger on the inside than the outside, opening onto a shifting, pitch-black labyrinth."),

    # --- 8. BIOGRAPHY & MEMOIR (10) ---
    ("I'm Glad My Mom Died", "Jennette McCurdy", "Memoir", 16.99, 25,
     "Former Nickelodeon star Jennette McCurdy delivers a candid, darkly funny memoir chronicling how she was pushed into child acting at age six by her abusive, narcissistic mother Debra, who strictly policed her weight, finances, and friendships. Even after landing a breakout role on iCarly, McCurdy spiraled into severe eating disorders, alcohol addiction, and destructive relationships—beginning the painful work of recovery and self-discovery only after her mother died of cancer."),
    ("Educated", "Tara Westover", "Memoir", 15.99, 19,
     "Born to survivalist, anti-government Mormon parents in the mountains of Idaho who stockpiled supplies for the End of Days and refused hospitals, birth certificates, and public schools, Tara Westover spent her youth working in her father's dangerous junkyard. Having never set foot in a classroom until age seventeen, she taught herself enough math, grammar, and science to pass the ACT, leave her family's violent grip, and eventually earn a PhD from Cambridge University."),
    ("Becoming", "Michelle Obama", "Memoir", 17.99, 14,
     "In a warm, deeply reflective memoir, former First Lady Michelle Obama traces her journey from a close-knit, working-class upbringing in a small apartment on Chicago's South Side to studying at Princeton and Harvard Law School. She shares candid insights into meeting and marrying Barack Obama, balancing motherhood with a demanding career, navigating the grueling pressures of presidential campaigns, and defining her own voice during eight historic years in the White House."),
    ("Spare", "Prince Harry", "Memoir", 19.99, 12,
     "Opening with the devastating morning in 1997 when twelve-year-old Prince Harry was told his mother Princess Diana had died in a Paris car crash—and forced to walk behind her coffin before millions—this memoir explores his life inside the British royal family. Harry recounts his struggles with unresolved grief, intense tabloid intrusion, finding purpose as an Apache helicopter pilot in Afghanistan, falling in love with Meghan Markle, and their decision to step back from royal duties."),
    ("Greenlights", "Matthew McConaughey", "Memoir", 16.50, 17,
     "Drawing from thirty-five years of personal diaries, poems, bumper stickers, and travel journals kept since he was fifteen, Academy Award-winning actor Matthew McConaughey shares colorful stories from his tough-love Texas upbringing and spontaneous road trips. Blending humor with hard-won philosophy, he reflects on breaking free from romantic-comedy typecasting during the 'McConaissance' and explains how to recognize and catch life's 'greenlights'—even when they arrive disguised as yellow or red ones."),
    ("Crying in H Mart", "Michelle Zauner", "Memoir", 15.50, 20,
     "Expanding on her viral New Yorker essay, Japanese Breakfast frontwoman Michelle Zauner reflects on growing up as one of the few Asian American kids in Eugene, Oregon, and her complicated relationship with her fierce, exacting Korean mother. When her mother is diagnosed with terminal pancreatic cancer while Michelle is in her twenties, Zauner moves home to care for her, holding onto her Korean heritage and grief through memories of shared meals, cooking, and wandering the aisles of H Mart."),
    ("Steve Jobs", "Walter Isaacson", "Biography", 18.99, 8,
     "Based on more than forty exclusive interviews with Steve Jobs over two years—alongside over a hundred interviews with family members, friends, adversaries, and colleagues—this definitive biography chronicles the rollercoaster life of Apple's co-founder. Isaacson examines how Jobs's intensity, perfectionism, and 'reality distortion field' drove him to revolutionize personal computers, animated movies, music, phones, and tablet computing while alienating those closest to him."),
    ("The Glass Castle", "Jeannette Walls", "Memoir", 14.99, 15,
     "Journalist Jeannette Walls recounts her turbulent, nomadic childhood raised by Rex and Rose Mary Walls, deeply flawed yet fiercely independent parents who moved their four children from town to town in the American Southwest before settling in a dilapidated West Virginia mining shack. While her charismatic, alcoholic father dreamed of building a solar-powered glass castle and her eccentric artist mother refused to cook or work, Jeannette and her siblings learned to fend for themselves and escape to New York."),
    ("When Breath Becomes Air", "Paul Kalanithi", "Memoir", 14.50, 13,
     "At age thirty-six, just as he is completing a decade of grueling training to become a neurosurgeon and neuroscientist, Paul Kalanithi is diagnosed with stage IV metastatic lung cancer. Shifting overnight from a doctor treating dying patients to a patient fighting to survive, Kalanithi reflects on literature, medicine, becoming a father, and what gives human life meaning when time is suddenly cut short, complete with a moving epilogue by his wife Lucy."),
    ("Born a Crime", "Trevor Noah", "Memoir", 15.99, 22,
     "Comedian and former Daily Show host Trevor Noah shares humorous, poignant stories of growing up in South Africa during the twilight and fall of apartheid. Born to a Black Xhosa mother and a white Swiss-German father at a time when their interracial union was punishable by five years in prison, Noah grew up hidden indoors—guided by his fearless, devout, rebellious mother Patricia, who taught him to navigate language, poverty, and racial divides with wit and resilience."),

    # --- 9. SELF-HELP & PSYCHOLOGY (10) ---
    ("The Psychology of Money", "Morgan Housel", "Self-Help", 15.99, 26,
     "Through nineteen short, engaging stories, behavioral finance writer Morgan Housel demonstrates that doing well with money has far less to do with mathematical formulas or spreadsheet intelligence than with everyday human behavior. Exploring themes like compounding, luck versus risk, ego, saving without a specific goal, and knowing when you have 'enough,' Housel shows how our personal history shapes how we invest, spend, and pursue financial freedom."),
    ("The Body Keeps the Score", "Bessel van der Kolk", "Psychology", 16.99, 18,
     "Drawing on over three decades of clinical work with combat veterans and trauma survivors, psychiatrist Bessel van der Kolk explains how severe psychological trauma literally rewires the brain's alarm system, impairs memory, and manifests physically throughout the body. Moving beyond traditional talk therapy and medication, he explores evidence-based pathways to healing—including EMDR, neurofeedback, mindfulness, yoga, and community theater—that help survivors reclaim ownership of their bodies and minds."),
    ("Thinking, Fast and Slow", "Daniel Kahneman", "Psychology", 17.50, 11,
     "Nobel Prize-winning behavioral economist Daniel Kahneman takes readers on a groundbreaking tour of the human mind by explaining the two competing systems that drive how we think and make choices. System 1 is fast, intuitive, and emotional, while System 2 is slower, more deliberative, and logical—and Kahneman reveals how overconfidence, framing effects, loss aversion, and cognitive biases distort our decisions in business, medicine, and daily life."),
    ("The Subtle Art of Not Giving a F*ck", "Mark Manson", "Self-Help", 14.99, 21,
     "Pushing back against decades of relentless self-help positivity, blogger Mark Manson argues that living a good life isn't about pretending everything is wonderful or avoiding problems, but about accepting human limitations and choosing better struggles. With blunt humor and philosophical grounding, he explains why we have a finite number of 'f*cks' to give and should reserve our energy for core values, honest responsibility, and meaningful relationships rather than superficial validation."),
    ("Man's Search for Meaning", "Viktor E. Frankl", "Psychology", 12.99, 23,
     "Viennese psychiatrist and neurologist Viktor E. Frankl chronicles his harrowing three years surviving inside Nazi concentration camps, including Auschwitz and Dachau, where he lost his parents, brother, and pregnant wife. Observing which prisoners retained the will to live under unimaginable brutality, Frankl introduces logotherapy—his existential psychological framework arguing that humanity's primary drive is not pleasure or power, but the discovery of purpose and meaning even amid unavoidable suffering."),
    ("Deep Work", "Cal Newport", "Self-Help", 15.50, 14,
     "Computer science professor Cal Newport argues that the ability to focus without distraction on cognitively demanding tasks—what he calls 'deep work'—is simultaneously becoming rarer in our hyper-connected economy and far more valuable. Backing his thesis with neuroscience and historical case studies from Carl Jung to Bill Gates, Newport lays out practical rules for quitting social media, scheduling distraction-free blocks, and training intense concentration to produce elite work in less time."),
    ("Quiet", "Susan Cain", "Psychology", 15.25, 12,
     "Combining cutting-edge psychology, neuroscience, and compelling portraits of historical and modern figures like Rosa Parks, Eleanor Roosevelt, and Steve Wozniak, Susan Cain traces how twentieth-century Western culture shifted toward an 'Extrovert Ideal' that undervalues quiet reflection. She demonstrates how introverts process stimulation differently, excel at deep listening and creative problem-solving, and can thrive in workplaces and classrooms built for louder personalities."),
    ("The 7 Habits of Highly Effective People", "Stephen R. Covey", "Self-Help", 16.50, 15,
     "Rejecting quick-fix personality tricks in favor of enduring character ethics, Stephen R. Covey presents a holistic, principle-centered framework for personal and interpersonal effectiveness. Structured as a progression from individual independence to collaborative interdependence, the book guides readers through being proactive, beginning with the end in mind, prioritizing important goals over urgent distractions, thinking win-win, seeking first to understand, synergizing, and sharpening the saw."),
    ("Four Thousand Weeks", "Oliver Burkeman", "Self-Help", 15.99, 10,
     "Pointing out that an eighty-year human lifespan amounts to roughly four thousand weeks, journalist Oliver Burkeman critiques modern productivity culture's obsession with clearing to-do lists and optimizing every minute. Drawing on ancient Stoic philosophers, psychologists, and spiritual thinkers, he offers a liberating, practical guide to embracing human finitude—encouraging readers to accept that they will never get everything done and to focus boldly on what truly counts."),
    ("The Four Agreements", "Don Miguel Ruiz", "Self-Help", 11.99, 19,
     "Rooted in ancient Toltec wisdom from southern Mexico, Don Miguel Ruiz explains how societal 'domestication' programs us from childhood with self-limiting beliefs and fears that rob us of peace and joy. To break free from unnecessary suffering, he outlines four simple yet challenging personal agreements to practice daily: be impeccable with your word, don't take anything personally, don't make assumptions, and always do your best."),

    # --- 10. SCIENCE & NONFICTION (10) ---
    ("A Short History of Nearly Everything", "Bill Bryson", "Science", 16.99, 13,
     "Frustrated by dry school textbooks that never explained how scientists actually discovered what they know, travel writer Bill Bryson embarks on an entertaining quest to understand the history of science. From the Big Bang and the weight of the Earth to atomic structure, plate tectonics, dinosaurs, and human evolution, Bryson interviews leading researchers and brings to life the eccentric, brilliant, and often rivalrous personalities behind humanity's greatest breakthroughs."),
    ("The Immortal Life of Henrietta Lacks", "Rebecca Skloot", "Nonfiction", 15.99, 11,
     "In 1951, cervical cancer cells harvested without consent from Henrietta Lacks, a poor thirty-one-year-old Black tobacco farmer in Baltimore, became the first 'immortal' human cell line—known as HeLa—capable of dividing indefinitely in a lab. While HeLa cells enabled the polio vaccine, chemotherapy, cloning, and gene mapping in a multibillion-dollar industry, Rebecca Skloot uncovers how Henrietta's children remained impoverished, uninsured, and unaware of their mother's legacy for decades."),
    ("Cosmos", "Carl Sagan", "Science", 16.50, 9,
     "Based on his landmark 1980 public television series, astronomer and science communicator Carl Sagan weaves together astrophysics, history, anthropology, and philosophy to trace fifteen billion years of cosmic evolution. Exploring the ancient Library of Alexandria, Johannes Kepler's laws, Mars exploration, black holes, and the origins of life, Sagan celebrates the scientific method as a candle in the dark and reminds humanity of its fragile place on a pale blue dot."),
    ("Outliers", "Malcolm Gladwell", "Nonfiction", 15.25, 17,
     "Challenging the conventional myth that self-made geniuses succeed through innate talent and grit alone, Malcolm Gladwell investigates the hidden cultural, historical, and environmental advantages behind extraordinary achievers. From birth-month cutoffs in Canadian junior hockey and the 10,000-hour practice rule behind Bill Gates and the Beatles to cultural legacies in aviation and math, Gladwell reveals how timing and opportunity shape success."),
    ("The Gene: An Intimate History", "Siddhartha Mukherjee", "Science", 17.99, 6,
     "Weaving together the sweeping scientific history of genetics—from Gregor Mendel's pea-plant experiments and Charles Darwin's theory of evolution to Watson and Crick's double helix and modern CRISPR gene editing—with his own family's recurring history of mental illness, physician Siddhartha Mukherjee illuminates how heredity encodes human identity, disease, and behavior while raising urgent ethical questions about rewriting the human genome."),
    ("Bad Blood", "John Carreyrou", "Nonfiction", 15.99, 14,
     "Pulitzer Prize-winning investigative journalist John Carreyrou delivers a gripping inside account of the rise and spectacular collapse of Theranos, the Silicon Valley blood-testing startup valued at nine billion dollars. Carreyrou exposes how charismatic Stanford dropout Elizabeth Holmes charmed media icons, politicians, and high-profile board members into backing a breakthrough finger-prick machine that never actually worked, relying on intimidation and fraud to hide the truth."),
    ("Astrophysics for People in a Hurry", "Neil deGrasse Tyson", "Science", 13.99, 20,
     "Distilling the biggest questions of space and time into witty, accessible, bite-sized chapters, astrophysicist Neil deGrasse Tyson guides busy readers through the origins of the universe. Covering the Big Bang, gravity, the speed of light, dark matter, dark energy, exoplanets, and the cosmic origins of the periodic table's elements, Tyson brings clarity and humor to the laws governing the cosmos."),
    ("Into Thin Air", "Jon Krakauer", "Nonfiction", 14.99, 12,
     "Sent by Outside magazine in 1996 to report on the growing commercialization of Mount Everest, journalist and experienced climber Jon Krakauer joined a guided expedition led by renowned New Zealand mountaineer Rob Hall. What began as a dream ascent turned into one of the deadliest disasters in Everest history when a ferocious rogue blizzard struck near the summit, trapping multiple teams in the 'Death Zone' and claiming eight lives."),
    ("The Emperor of All Maladies", "Siddhartha Mukherjee", "Science", 17.50, 5,
     "Structured as a sweeping, compassionate 'biography' of cancer, oncologist and researcher Siddhartha Mukherjee traces humanity's four-thousand-year struggle against the disease, from its earliest mention on an ancient Egyptian papyrus to modern targeted molecular therapies. Blending gripping patient stories with the history of radical surgeries, radiation, chemotherapy, and public health campaigns, Mukherjee illuminates both the cellular resilience of cancer and the ingenuity of those fighting to cure it."),
    ("Guns, Germs, and Steel", "Jared Diamond", "Nonfiction", 16.99, 8,
     "Prompted by a question from a New Guinean politician about why Europeans accumulated so much material wealth and power, biogeographer Jared Diamond synthesizes archaeology, linguistics, genetics, and ecology to explain the broad patterns of human history. Diamond demonstrates that Eurasian societies conquered other continents not because of biological superiority, but due to geographic advantages in domesticable wild plants, large mammals, and east-west continental axes.")
]

# topic, content (2-3 sentences, specific numbers)
POLICIES = [
    ("returns",
     "Items can be returned within 30 days of delivery if they are unread and in their original condition, with the receipt or order number. "
     "Refunds go back to the original payment method within 5 to 7 business days after we receive the return. "
     "Return shipping is free for damaged or incorrect items, but other returns cost a flat $4.00 deducted from the refund."),
    ("shipping",
     "Standard shipping costs $3.00 within Phnom Penh and arrives in 1 to 3 business days, and $5.00 to other provinces, arriving in 3 to 6 business days. "
     "Orders over $25.00 ship free anywhere in Cambodia. "
     "Orders are processed within 1 business day and a tracking number is sent by email once the order ships."),
    ("hours",
     "Our online store accepts orders 24 hours a day, 7 days a week. "
     "Customer support is available Monday to Saturday from 9:00 AM to 6:00 PM and is closed on Sundays and public holidays. "
     "Messages sent outside those hours are answered the next business day."),
    ("payment",
     "We accept Visa, Mastercard, ABA Pay and cash on delivery. "
     "Cash on delivery is available for orders under $50.00 and carries a $1.00 handling fee. "
     "Card payments are charged securely when the order is placed."),
    ("gift cards",
     "Gift cards are sold in $10, $25, $50 and $100 amounts and never expire. "
     "A gift card balance can be combined with another payment method at checkout. "
     "Lost or stolen gift cards cannot be replaced, so keep the code in a safe place."),
]

# order_number,user_id, customer_phone, shipping_status, [(book title, quantity), ...]
ORDERS = [
    ("BK1001", "923b3599-0610-44c7-988e-1923279b6b9b", "012345678", "processing",    [("Dune", 1), ("Atomic Habits", 1)]),
    ("BK1002", "0f65fdec-01b1-4ed0-81bd-5962567d943c", "098765432", "processing", [("Emma", 2)]),
    ("BK1003", "c5ebd8e7-a8a7-412c-9c84-069dc05227e9" ,"012987654", "shipped",    [("The Silent Patient", 1), ("Gone Girl", 1), ("Sapiens", 1)]),
    ("BK1004", "098d1101-8e75-4f05-8bcb-d2b386036d2c", "085112233", "processing", [("Pride and Prejudice", 1)]),
    ("BK1005", "ec6d89fc-58e3-4670-b60b-823d0d32f86e", "077654321", "shipped",    [("The Name of the Wind", 1)]),
    ("BK1006", "b4cbeb25-dee1-47cc-bb90-ae0791ef4ccc", "010203040", "processing", [("Dune", 2), ("Sapiens", 1)]),
]


def seed():
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()
    try:
        # Clear seed tables so the script can be re-run safely (children first)
        db.query(OrderItem).delete()
        db.query(Orders).delete()
        db.query(Book).delete()
        db.query(Policy).delete()
        db.commit()

        for title, author, genre, price, stock, description in BOOKS:
            db.add(Book(title=title, author=author, genre=genre,
                        price=price, stock=stock, description=description))

        for topic, content in POLICIES:
            db.add(Policy(topic=topic, content=content))

        for order_number, user_id, phone, status, _ in ORDERS:
            db.add(Orders(order_number=order_number, user_id=user_id,customer_phone=phone,
                          shipping_status=status,))

        db.commit()

        # Look up generated ids, then add the order items
        for order_number, _, _, _, items in ORDERS:
            order = db.query(Orders).filter(Orders.order_number == order_number).first()
            for title, quantity in items:
                book = db.query(Book).filter(Book.title == title).first()
                db.add(OrderItem(order_id=order.id, book_title=book.title, quantity=quantity))

        db.commit()
        print(f"Seeded {len(BOOKS)} books, {len(POLICIES)} policies, "
              f"{len(ORDERS)} orders.")
    except Exception:
        db.rollback()
        raise
    finally:
        db.close()


if __name__ == "__main__":
    seed()
