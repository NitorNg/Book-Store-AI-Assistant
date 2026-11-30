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
     "A young woman enters a brutal war college for dragon riders where survival is never guaranteed."),
    ("The Poppy War", "R.F. Kuang", "Fantasy", 16.50, 9,
     "A war orphan discovers lethal shamanic powers while attending an elite military academy."),
    ("A Court of Thorns and Roses", "Sarah J. Maas", "Fantasy", 14.99, 24,
     "A huntress is dragged into a treacherous magical land after killing a wolf in the woods."),
    ("The Way of Kings", "Brandon Sanderson", "Fantasy", 21.99, 7,
     "Warriors, scholars, and slaves navigate a storm-ravaged world on the brink of ancient ruin."),
    ("The Priory of the Orange Tree", "Samantha Shannon", "Fantasy", 19.50, 5,
     "A divided world must unite against an ancient dragon threat rising from the depths."),
    ("The House in the Cerulean Sea", "TJ Klune", "Fantasy", 15.25, 18,
     "A by-the-book caseworker investigates an orphanage housing six dangerous magical youths."),
    ("Babel", "R.F. Kuang", "Fantasy", 17.99, 11,
     "Students at Oxford's Royal Institute of Translation wield silver-working magic fueled by language."),
    ("The Lies of Locke Lamora", "Scott Lynch", "Fantasy", 14.50, 0,
     "An orphan thief and his gang pull off elaborate con games in a Venice-like fantasy city."),
    ("Mistborn: The Final Empire", "Brandon Sanderson", "Fantasy", 13.99, 14,
     "A street urchin discovers rare allomantic powers and joins a crew plotting to overthrow an immortal tyrant."),
    ("Circe", "Madeline Miller", "Fantasy", 15.99, 20,
     "Banished to a deserted island, a minor goddess hones her witchcraft and crosses paths with mortal heroes."),

    # --- 2. SCIENCE FICTION (10) ---
    ("Three-Body Problem", "Cixin Liu", "Science Fiction", 16.99, 12,
     "A secret military project makes contact with an alien civilization on the brink of destruction."),
    ("Red Rising", "Pierce Brown", "Science Fiction", 14.99, 16,
     "A lowborn miner infiltrates the ruling elite of Mars to spark a bloody revolution."),
    ("Dark Matter", "Blake Crouch", "Science Fiction", 15.50, 8,
     "A physicist is kidnapped and wakes up in an alternate reality where his life took a different path."),
    ("The Martian", "Andy Weir", "Science Fiction", 14.25, 19,
     "Stranded alone on Mars, an astronaut uses ingenuity and botany to survive until rescue."),
    ("Children of Time", "Adrian Tchaikovsky", "Science Fiction", 16.75, 4,
     "Humanity's last survivors encounter a terraformed planet ruled by rapidly evolving spiders."),
    ("Neuromancer", "William Gibson", "Science Fiction", 12.99, 6,
     "A washed-up computer hacker is hired for one last heist against a powerful artificial intelligence."),
    ("Klara and the Sun", "Kazuo Ishiguro", "Science Fiction", 15.99, 10,
     "An observant Artificial Friend watches the world from a store window, hoping to be chosen by a child."),
    ("Hyperion", "Dan Simmons", "Science Fiction", 16.50, 0,
     "Seven pilgrims travel to a distant world to confront a terrifying creature that controls time."),
    ("Recursion", "Blake Crouch", "Science Fiction", 14.80, 13,
     "A detective investigates a mysterious syndrome that implants vivid memories of lives never lived."),
    ("Foundation", "Isaac Asimov", "Science Fiction", 13.50, 9,
     "A mathematician uses predictive science to preserve human knowledge as a galactic empire collapses."),

    # --- 3. THRILLER (10) ---
    ("The Housemaid", "Freida McFadden", "Thriller", 12.99, 28,
     "A young woman takes a live-in housekeeping job for a wealthy family hiding dark secrets."),
    ("Verity", "Colleen Hoover", "Thriller", 13.99, 21,
     "A struggling writer discovers an unfinished, chilling autobiography while finishing an injured author's series."),
    ("The Guest List", "Lucy Foley", "Thriller", 14.50, 11,
     "A glamorous wedding on a remote Irish island turns deadly when a storm cuts off the mainland."),
    ("Sharp Objects", "Gillian Flynn", "Thriller", 13.25, 7,
     "A reporter returns to her Missouri hometown to cover the murders of two young girls."),
    ("The Girl with the Dragon Tattoo", "Stieg Larsson", "Thriller", 15.99, 14,
     "A disgraced journalist and a brilliant hacker investigate a wealthy family's decades-old disappearance."),
    ("Behind Closed Doors", "B.A. Paris", "Thriller", 12.50, 5,
     "Behind the facade of a picture-perfect marriage lies a terrifying prison of control."),
    ("The Woman in the Window", "A.J. Finn", "Thriller", 13.80, 0,
     "An agoraphobic woman spies on her new neighbors and witnesses a shocking crime."),
    ("None of This Is True", "Lisa Jewell", "Thriller", 15.99, 17,
     "A podcaster becomes the subject of her own show after meeting a woman born on the exact same day."),
    ("Then She Was Gone", "Lisa Jewell", "Thriller", 13.40, 12,
     "Ten years after her teenage daughter vanishes, a mother meets a man whose daughter looks eerily familiar."),
    ("The Thursday Murder Club", "Richard Osman", "Thriller", 14.99, 19,
     "Four retirement village friends investigate unsolved crimes until a real murder happens on their doorstep."),

    # --- 4. ROMANCE (10) ---
    ("Book Lovers", "Emily Henry", "Romance", 13.99, 22,
     "A cutthroat literary agent and a brooding editor keep bumping into each other in a small town."),
    ("The Love Hypothesis", "Ali Hazelwood", "Romance", 14.50, 16,
     "A PhD candidate enters a fake relationship with a notoriously intimidating young professor."),
    ("Beach Read", "Emily Henry", "Romance", 13.50, 14,
     "A romance author and a literary fiction writer swap genres for the summer to cure writer's block."),
    ("People We Meet on Vacation", "Emily Henry", "Romance", 14.25, 19,
     "Two best friends with opposite personalities take one final trip to repair a fallout."),
    ("It Ends with Us", "Colleen Hoover", "Romance", 14.99, 25,
     "A young woman's new romance is complicated when her first love unexpectedly reappears."),
    ("Red, White & Royal Blue", "Casey McQuiston", "Romance", 14.99, 11,
     "The First Son of the United States and a British prince stage a fake friendship that turns into love."),
    ("The Seven Husbands of Evelyn Hugo", "Taylor Jenkins Reid", "Romance", 15.99, 30,
     "An aging Hollywood icon reveals the truth behind her glamorous life and scandalous marriages."),
    ("Outlander", "Diana Gabaldon", "Romance", 16.99, 8,
     "A WWII combat nurse is swept back in time to 18th-century Scotland and meets a dashing warrior."),
    ("The Hating Game", "Sally Thorne", "Romance", 13.75, 9,
     "Two executive assistants locked in a bitter workplace rivalry realize their tension is attraction."),
    ("Happy Place", "Emily Henry", "Romance", 15.50, 17,
     "A broken-up couple pretends to still be together during their annual group getaway in Maine."),

    # --- 5. HISTORICAL FICTION (10) ---
    ("The Nightingale", "Kristin Hannah", "Historical Fiction", 15.99, 18,
     "Two sisters in Nazi-occupied France take vastly different paths to survive and resist."),
    ("All the Light We Cannot See", "Anthony Doerr", "Historical Fiction", 16.50, 14,
     "The paths of a blind French girl and a German orphan boy collide in occupied France during WWII."),
    ("The Women", "Kristin Hannah", "Historical Fiction", 18.99, 23,
     "A young nurse serves in the Vietnam War and struggles to adjust to a divided country back home."),
    ("Pachinko", "Min Jin Lee", "Historical Fiction", 16.99, 12,
     "Four generations of a Korean family endure hardship, discrimination, and resilience in 20th-century Japan."),
    ("The Book Thief", "Markus Zusak", "Historical Fiction", 13.99, 15,
     "Narrated by Death, a young girl in Nazi Germany steals books and shares them with a hidden Jewish man."),
    ("A Gentleman in Moscow", "Amor Towles", "Historical Fiction", 15.50, 10,
     "A Russian aristocrat is sentenced to spend the rest of his life inside a luxury Moscow hotel."),
    ("Lessons in Chemistry", "Bonnie Garmus", "Historical Fiction", 16.99, 21,
     "A brilliant 1960s female chemist becomes the unlikely host of a revolutionary cooking show."),
    ("The Song of Achilles", "Madeline Miller", "Historical Fiction", 14.99, 16,
     "A retelling of the Trojan War seen through the eyes of Patroclus and his bond with Achilles."),
    ("Homegoing", "Yaa Gyasi", "Historical Fiction", 15.25, 7,
     "Traces the parallel descendants of two half-sisters in Ghana across three hundred years of history."),
    ("Demon Copperhead", "Barbara Kingsolver", "Historical Fiction", 17.99, 13,
     "A modern reimagining of David Copperfield set in the opioid crisis of rural Appalachia."),

    # --- 6. LITERARY & CONTEMPORARY FICTION (10) ---
    ("Tomorrow, and Tomorrow, and Tomorrow", "Gabrielle Zevin", "Literary Fiction", 16.99, 20,
     "Two childhood friends reunite in college and build a wildly successful video game company."),
    ("The Midnight Library", "Matt Haig", "Literary Fiction", 14.99, 24,
     "Between life and death lies a library where every book lets a woman try a different life choice."),
    ("Normal People", "Sally Rooney", "Literary Fiction", 13.99, 15,
     "Two Irish teenagers weave in and out of each other's lives from high school through university."),
    ("A Man Called Ove", "Fredrik Backman", "Literary Fiction", 14.50, 18,
     "A grumpy widower's strict daily routine is upended when a lively young family moves in next door."),
    ("Where the Crawdads Sing", "Delia Owens", "Literary Fiction", 15.99, 19,
     "An isolated marsh girl becomes the prime suspect when a popular young man is found dead."),
    ("Eleanor Oliphant Is Completely Fine", "Gail Honeyman", "Literary Fiction", 14.25, 11,
     "A socially awkward office worker's lonely existence changes after an act of kindness."),
    ("The Kite Runner", "Khaled Hosseini", "Literary Fiction", 14.99, 13,
     "A wealthy boy in Kabul betrays his closest friend, leading to a lifelong quest for redemption."),
    ("Little Fires Everywhere", "Celeste Ng", "Literary Fiction", 14.75, 9,
     "An enigmatic artist and her daughter upend the carefully ordered lives of a suburban family."),
    ("Anxious People", "Fredrik Backman", "Literary Fiction", 15.50, 14,
     "A failed bank robber accidentally takes a group of strangers hostage during an apartment open house."),
    ("The Alchemist", "Paulo Coelho", "Literary Fiction", 12.99, 27,
     "An Andalusian shepherd boy travels to Egypt in search of treasure and discovers his personal legend."),

    # --- 7. HORROR & GOTHIC (10) ---
    ("The Shining", "Stephen King", "Horror", 14.99, 16,
     "A recovering alcoholic takes a winter caretaker job at an isolated hotel haunted by malevolent forces."),
    ("Mexican Gothic", "Silvia Moreno-Garcia", "Horror", 15.50, 12,
     "A 1950s socialite travels to a decaying Mexican mansion to rescue her cousin from a sinister family."),
    ("It", "Stephen King", "Horror", 18.99, 9,
     "Seven outcast kids confront an ancient, shape-shifting evil that emerges every twenty-seven years."),
    ("The Haunting of Hill House", "Shirley Jackson", "Horror", 13.50, 8,
     "Four seekers stay at a notoriously haunted mansion where the house itself seems alive."),
    ("Dracula", "Bram Stoker", "Horror", 10.99, 15,
     "A Transylvanian vampire moves to England to spread his undead curse, opposed by a small band of allies."),
    ("Frankenstein", "Mary Shelley", "Horror", 9.99, 21,
     "A young scientist creates a sentient creature in an unorthodox experiment with tragic consequences."),
    ("Pet Sematary", "Stephen King", "Horror", 14.50, 11,
     "A family discovers a mysterious burial ground behind their new home with the power to raise the dead."),
    ("Tender Is the Flesh", "Agustina Bazterrica", "Horror", 14.99, 6,
     "In a society where animal meat is toxic, humans are legally bred and processed for consumption."),
    ("The Only Good Indians", "Stephen Graham Jones", "Horror", 15.25, 7,
     "Four Indigenous friends are stalked by a vengeful entity tied to a disturbing elk hunt from their youth."),
    ("House of Leaves", "Mark Z. Danielewski", "Horror", 22.99, 4,
     "A family discovers their new house is larger on the inside than the outside, concealing a dark labyrinth."),

    # --- 8. BIOGRAPHY & MEMOIR (10) ---
    ("I'm Glad My Mom Died", "Jennette McCurdy", "Memoir", 16.99, 25,
     "A former Nickelodeon child star recounts her struggles with eating disorders, addiction, and abuse."),
    ("Educated", "Tara Westover", "Memoir", 15.99, 19,
     "Raised by survivalists in rural Idaho without formal schooling, a woman earns a PhD from Cambridge."),
    ("Becoming", "Michelle Obama", "Memoir", 17.99, 14,
     "The former First Lady reflects on her childhood in Chicago, motherhood, and life in the White House."),
    ("Spare", "Prince Harry", "Memoir", 19.99, 12,
     "The Duke of Sussex offers an unfiltered account of royal life, grief, and stepping back from duty."),
    ("Greenlights", "Matthew McConaughey", "Memoir", 16.50, 17,
     "The Academy Award-winning actor shares life lessons, stories, and philosophy from his personal diaries."),
    ("Crying in H Mart", "Michelle Zauner", "Memoir", 15.50, 20,
     "An indie musician reflects on growing up Korean American and grieving her mother's death from cancer."),
    ("Steve Jobs", "Walter Isaacson", "Biography", 18.99, 8,
     "An authorized biography chronicling the intense life and creative genius of Apple's co-founder."),
    ("The Glass Castle", "Jeannette Walls", "Memoir", 14.99, 15,
     "A resilient journalist recounts her deeply dysfunctional, nomadic upbringing with eccentric parents."),
    ("When Breath Becomes Air", "Paul Kalanithi", "Memoir", 14.50, 13,
     "A young neurosurgeon diagnosed with terminal lung cancer reflects on what makes life worth living."),
    ("Born a Crime", "Trevor Noah", "Memoir", 15.99, 22,
     "The comedian shares humorous and poignant stories of growing up mixed-race in apartheid South Africa."),

    # --- 9. SELF-HELP & PSYCHOLOGY (10) ---
    ("The Psychology of Money", "Morgan Housel", "Self-Help", 15.99, 26,
     "Timeless lessons on wealth, greed, and happiness exploring how human behavior drives financial decisions."),
    ("The Body Keeps the Score", "Bessel van der Kolk", "Psychology", 16.99, 18,
     "A leading psychiatrist explores how trauma reshapes both body and brain and pathways to recovery."),
    ("Thinking, Fast and Slow", "Daniel Kahneman", "Psychology", 17.50, 11,
     "A Nobel laureate explains the two systems that drive the way we think, judge, and make choices."),
    ("The Subtle Art of Not Giving a F*ck", "Mark Manson", "Self-Help", 14.99, 21,
     "A counterintuitive approach to living a good life by accepting limitations and choosing what truly matters."),
    ("Man's Search for Meaning", "Viktor E. Frankl", "Psychology", 12.99, 23,
     "A Holocaust survivor and psychiatrist argues that finding purpose is humanity's primary driving force."),
    ("Deep Work", "Cal Newport", "Self-Help", 15.50, 14,
     "Rules for focused success in a distracted world to master hard skills and produce elite results."),
    ("Quiet", "Susan Cain", "Psychology", 15.25, 12,
     "Explores the hidden power of introverts in a culture that relentlessly prizes extroversion."),
    ("The 7 Habits of Highly Effective People", "Stephen R. Covey", "Self-Help", 16.50, 15,
     "A principle-centered framework for solving personal and professional problems with integrity."),
    ("Four Thousand Weeks", "Oliver Burkeman", "Self-Help", 15.99, 10,
     "A philosophical time-management guide embracing human finitude instead of trying to do everything."),
    ("The Four Agreements", "Don Miguel Ruiz", "Self-Help", 11.99, 19,
     "A practical code of conduct rooted in ancient Toltec wisdom for personal freedom and happiness."),

    # --- 10. SCIENCE & NONFICTION (10) ---
    ("A Short History of Nearly Everything", "Bill Bryson", "Science", 16.99, 13,
     "An entertaining exploration of science, from the Big Bang to the rise of human civilization."),
    ("The Immortal Life of Henrietta Lacks", "Rebecca Skloot", "Nonfiction", 15.99, 11,
     "The story of a poor Black tobacco farmer whose cells were taken without consent and revolutionized medicine."),
    ("Cosmos", "Carl Sagan", "Science", 16.50, 9,
     "A classic journey through space, time, and the evolution of science and human curiosity."),
    ("Outliers", "Malcolm Gladwell", "Nonfiction", 15.25, 17,
     "Examines the hidden factors—culture, timing, and practice—behind extraordinary human success."),
    ("The Gene: An Intimate History", "Siddhartha Mukherjee", "Science", 17.99, 6,
     "A comprehensive history of genetics, heredity, and how DNA shapes human identity and disease."),
    ("Bad Blood", "John Carreyrou", "Nonfiction", 15.99, 14,
     "The inside story of the rise and collapse of Theranos, a multibillion-dollar Silicon Valley biotech fraud."),
    ("Astrophysics for People in a Hurry", "Neil deGrasse Tyson", "Science", 13.99, 20,
     "Bite-sized chapters explaining dark matter, black holes, and quantum mechanics for busy readers."),
    ("Into Thin Air", "Jon Krakauer", "Nonfiction", 14.99, 12,
     "A firsthand account of the catastrophic 1996 Mount Everest disaster that claimed eight climbers' lives."),
    ("The Emperor of All Maladies", "Siddhartha Mukherjee", "Science", 17.50, 5,
     "A Pulitzer Prize-winning biography of cancer, tracing its history from ancient times to modern cures."),
    ("Guns, Germs, and Steel", "Jared Diamond", "Nonfiction", 16.99, 8,
     "Investigates why Eurasian civilizations conquered others through geography, agriculture, and immunity."),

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

# order_number, customer_phone, shipping_status, [(book title, quantity), ...]
ORDERS = [
    ("BK1001", "012345678", "shipped",    [("Dune", 1), ("Atomic Habits", 1)]),
    ("BK1002", "098765432", "processing", [("Emma", 2)]),
    ("BK1003", "012987654", "shipped",    [("The Silent Patient", 1), ("Gone Girl", 1), ("Sapiens", 1)]),
    ("BK1004", "085112233", "processing", [("Pride and Prejudice", 1)]),
    ("BK1005", "077654321", "shipped",    [("The Name of the Wind", 1)]),
    ("BK1006", "010203040", "processing", [("Dune", 2), ("Sapiens", 1)]),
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

        for order_number, phone, status, _ in ORDERS:
            db.add(Orders(order_number=order_number, customer_phone=phone,
                          shipping_status=status))

        db.commit()

        # Look up generated ids, then add the order items
        for order_number, _, _, items in ORDERS:
            order = db.query(Orders).filter(Orders.order_number == order_number).first()
            for title, quantity in items:
                book = db.query(Book).filter(Book.title == title).first()
                db.add(OrderItem(order_id=order.id, book_id=book.id, quantity=quantity))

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
