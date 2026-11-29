"""Site content. Edit placeholders marked TODO before going live."""

SITE = {
    "name": "Nirgudkar Healthcare",
    "doctor": "Dr Isha Nirgudkar",
    "tagline": "Thoughtful, modern eye care in Thane",
    "city": "Thane, Maharashtra",
    # TODO: replace with real details
    "phone": "+91 00000 00000",
    "phone_href": "+910000000000",
    "email": "contact@example.com",
    "address": "Clinic address, Thane West, Maharashtra 400602",
    "hours": [
        ("Monday – Saturday", "10:00 am – 1:00 pm, 5:00 pm – 8:00 pm"),
        ("Sunday", "By appointment"),
    ],
    "map_query": "Thane, Maharashtra",
    "whatsapp": "910000000000",
    "base_url": "",  # e.g. https://taksh1410.github.io/nirgudkar-healthcare
}

SERVICES = [
    ("👁️", "Comprehensive eye examination",
     "Vision testing, eye pressure and a dilated retinal check for adults and children, with accurate spectacle prescriptions."),
    ("🔬", "Cataract & phaco surgery",
     "Stitch-less phacoemulsification, including complicated and hard cataracts, often under topical (drop) anaesthesia."),
    ("✨", "Premium lens implants",
     "Advanced monofocal, toric, multifocal and EDOF lenses, chosen around your lifestyle and eye measurements."),
    ("🎯", "Glaucoma assessment",
     "Pressure, optic nerve and visual field evaluation, laser iridotomy and long-term monitoring."),
    ("🩸", "Diabetic & retina screening",
     "Dilated retina checks for diabetes and other retinal disorders, with timely referral for treatment."),
    ("🌿", "Pterygium & eyelid surgery",
     "Pterygium excision with conjunctival autograft (glue or suture technique) and chalazion removal."),
    ("⚡", "YAG laser procedures",
     "YAG capsulotomy for clouding after cataract surgery and YAG iridotomy for narrow angles."),
    ("💧", "Dry eye & allergy care",
     "Relief for burning, watering and screen-related discomfort."),
    ("🧒", "Paediatric eye care",
     "Gentle vision screening, squint and lazy-eye checks, and myopia control advice."),
    ("🚨", "Eye infections & injuries",
     "Prompt assessment of red eye, pain, foreign bodies and sudden vision change."),
]

DOCTOR = {
    "credentials": "MBBS, DNB (Ophthalmology), FAICO (Cataract), Fellowship in Cataract & IOL",
    "stats": [
        ("5,000+", "eye surgeries performed"),
        ("4,000+", "independent cataract surgeries"),
        ("1,000+", "phacoemulsification surgeries"),
        ("FAICO", "earned early in her career"),
    ],
    "bio": [
        "Dr Isha Nirgudkar is a cataract and phaco surgeon who grew up in Thane and has returned home to practise. "
        "Early in her career she has already performed more than 5,000 eye surgeries, including over 4,000 independent "
        "cataract surgeries and more than 1,000 phacoemulsification procedures, many of them complicated cases.",
        "She earned the FAICO (Fellowship of the All India Collegium of Ophthalmology) in Cataract and Phacoemulsification "
        "early in her career, completed an 18-month Fellowship in Cataract and IOL at Sankara Eye Hospital, Panvel, and has "
        "cleared two parts of the International Council of Ophthalmology's FICO examinations.",
        "Before founding her own clinic she worked as a consultant at Pramukhswami Eye Hospital, Sion, and at Thane Eye "
        "Care Hospital, and operated on patients aboard the Lifeline Express, India's hospital train, with the Impact "
        "India Foundation. She regularly conducts eye camps in rural Maharashtra.",
    ],
    "expertise": [
        "Phacoemulsification with advanced monofocal, toric, multifocal and EDOF lenses",
        "Complicated cataract: posterior capsule rupture, zonular dialysis with capsular tension ring, anterior vitrectomy, iris-claw lens",
        "Hard cataracts and topical-anaesthesia surgery",
        "Pterygium excision with conjunctival autograft (glue and suture)",
        "YAG capsulotomy and YAG iridotomy",
        "Paediatric eye checks and spectacle prescription",
    ],
    "education": [
        ("FAICO – Cataract & Phacoemulsification", "All India Ophthalmological Society (AIOS)"),
        ("Fellowship in Cataract & IOL (18 months, 2,500+ surgeries)", "Sankara Eye Hospital, Panvel · 2025"),
        ("FICO – two parts cleared", "International Council of Ophthalmology · 2024"),
        ("DNB Ophthalmology – first attempt, first class", "Dr Agarwal's Eye Hospital, Cuttack · 2023"),
        ("MBBS – first class, distinction in first year", "Kasturba Medical College, Manipal University, Mangalore · 2020"),
    ],
    "experience": [
        ("Consultant Ophthalmologist", "Nirgudkar Healthcare & Eye Clinic, Thane", "2026 – present"),
        ("Consultant", "Pramukhswami Eye Hospital, Sion, Mumbai", "2025 – 2026"),
        ("Consultant", "Thane Eye Care Hospital, Thane", "2025"),
        ("Cataract surgeon, Lifeline Express", "Impact India Foundation, Angul, Odisha", "2023"),
    ],
    "talks": [
        ("APAO 2024, Bali", "Lacrimal gland botulinum toxin injection in intractable epiphora; Stargardt disease in siblings"),
        ("APAO–AIOC 2025, New Delhi", "Road to clarity: ocular health among auto-rickshaw drivers"),
        ("VISION 2020 India, Ahmedabad, 2025", "From blur to bright: school eye screening for underprivileged children"),
        ("Bombay Ophthalmic Association 2026", "Invited speaker, Conversations beyond Ophthalmology"),
        ("EIZOCON 2022, OSOCON 2021, WOS 2021, LVPEI Eye-PEP 2021", "Paediatric cataract membranectomy, glued IOL, optic neuritis and more"),
    ],
    "research": [
        "Efficacy of lacrimal gland botulinum toxin injection in intractable epiphora: a prospective study (accepted)",
        "Assessing astigmatic prediction errors: a comparison of two toric IOL calculation methods",
        "Impact of a school-based eye screening initiative for underprivileged children in Western India",
    ],
    "languages": "English, Hindi, Marathi and Odia",
}

# Each FAQ: question, answer (HTML), list of (label, url) sources
FAQ = [
    ("How often should adults have their eyes checked?",
     "Healthy adults with no symptoms are generally advised to have a baseline exam in their 20s and 30s, "
     "more often from about 40 onwards, and every one to two years after 60. People with diabetes, a family history "
     "of glaucoma, high myopia or other risk factors usually need yearly or more frequent exams. "
     "Dr Nirgudkar will set a schedule that suits you.",
     [("American Academy of Ophthalmology – Eye exam frequency", "https://www.aao.org/eye-health/tips-prevention/how-often-get-eye-exam"),
      ("NHS – Eye tests", "https://www.nhs.uk/nhs-services/opticians/eye-tests/")]),
    ("What are the warning signs that need urgent attention?",
     "Sudden loss or blurring of vision, new floaters or flashes of light, a curtain-like shadow over vision, "
     "severe eye pain, a red painful eye with reduced vision, or an eye injury need same-day assessment. "
     "Do not wait for a routine appointment.",
     [("NHS – Eye emergencies", "https://www.nhs.uk/conditions/eye-problems/"),
      ("American Academy of Ophthalmology – Eye emergencies", "https://www.aao.org/eye-health/tips-prevention/eye-emergency")]),
    ("Do I need an eye check if I see well?",
     "Yes. Glaucoma, early diabetic retinopathy and some other conditions cause no symptoms in their early stages. "
     "A dilated exam can find them before vision is lost.",
     [("National Eye Institute – Glaucoma", "https://www.nei.nih.gov/learn-about-eye-health/eye-conditions-and-diseases/glaucoma"),
      ("National Eye Institute – Diabetic retinopathy", "https://www.nei.nih.gov/learn-about-eye-health/eye-conditions-and-diseases/diabetic-retinopathy")]),
    ("What is a cataract and when is surgery needed?",
     "A cataract is clouding of the eye's natural lens, which causes blurred or dim vision and glare. "
     "Surgery, in which the cloudy lens is replaced with a clear artificial one, is usually considered when the cataract "
     "interferes with daily life such as reading, driving or recognising faces. It is not an emergency in most cases, "
     "so you can decide together with your doctor.",
     [("National Eye Institute – Cataracts", "https://www.nei.nih.gov/learn-about-eye-health/eye-conditions-and-diseases/cataracts"),
      ("NHS – Cataracts", "https://www.nhs.uk/conditions/cataracts/")]),
    ("Can glaucoma be cured?",
     "Glaucoma cannot be cured, and vision already lost cannot be restored, but treatment with eye drops, laser or surgery "
     "can slow or stop further damage. Lifelong follow-up is important.",
     [("American Academy of Ophthalmology – What is glaucoma?", "https://www.aao.org/eye-health/diseases/what-is-glaucoma"),
      ("NHS – Glaucoma", "https://www.nhs.uk/conditions/glaucoma/")]),
    ("I have diabetes. How often should I get my retina checked?",
     "Most guidelines advise a dilated retinal exam at diagnosis for type 2 diabetes and at least yearly afterwards, "
     "sooner if retinopathy is found or in pregnancy. Good control of blood sugar, blood pressure and cholesterol lowers risk.",
     [("National Eye Institute – Diabetic retinopathy", "https://www.nei.nih.gov/learn-about-eye-health/eye-conditions-and-diseases/diabetic-retinopathy"),
      ("NHS – Diabetic eye screening", "https://www.nhs.uk/conditions/diabetic-eye-screening/")]),
    ("Do screens damage my eyes?",
     "Screen use has not been shown to cause permanent eye damage, but long sessions can cause digital eye strain: "
     "tired, dry, uncomfortable eyes and headaches. Take regular breaks (for example the 20-20-20 rule), blink often and "
     "check lighting and screen distance.",
     [("American Academy of Ophthalmology – Computer use and your eyes", "https://www.aao.org/eye-health/tips-prevention/computer-usage"),
      ("National Eye Institute – Digital eye strain", "https://www.nei.nih.gov/learn-about-eye-health/healthy-vision/keep-eyes-healthy")]),
    ("At what age should children have their eyes tested?",
     "Newborns are checked soon after birth, and children should have vision screening at regular visits through "
     "the preschool years. A full eye exam is advised if a child squints, sits close to the TV, rubs their eyes a lot, "
     "complains of headaches, or struggles at school.",
     [("American Academy of Ophthalmology – Children's eye screening", "https://www.aao.org/eye-health/tips-prevention/children-eye-screening"),
      ("NHS – Children's eye health", "https://www.nhs.uk/conditions/lazy-eye/")]),
    ("Can children's short-sightedness (myopia) be slowed down?",
     "Myopia is increasing worldwide. Spending more time outdoors is associated with lower risk, and some treatments "
     "such as low-dose atropine drops or specially designed lenses can slow progression in selected children. "
     "These should be prescribed after an eye exam.",
     [("World Health Organization – Blindness and vision impairment", "https://www.who.int/news-room/fact-sheets/detail/blindness-and-visual-impairment"),
      ("National Eye Institute – Myopia", "https://www.nei.nih.gov/learn-about-eye-health/eye-conditions-and-diseases/nearsightedness-myopia")]),
    ("What can I do for dry, burning or watery eyes?",
     "Lubricating drops, regular breaks from screens, warm compresses, avoiding direct air-conditioner or fan airflow and "
     "staying hydrated often help. Persistent symptoms should be examined, as dry eye has several causes and "
     "different treatments.",
     [("American Academy of Ophthalmology – What is dry eye?", "https://www.aao.org/eye-health/diseases/what-is-dry-eye"),
      ("NHS – Dry eyes", "https://www.nhs.uk/conditions/dry-eyes/")]),
    ("Is it safe to use eye drops from the pharmacy without a prescription?",
     "Plain lubricating drops are generally safe, but steroid-containing or 'redness-relief' drops can cause "
     "serious harm such as raised eye pressure or masked infection if used without advice. Please have a red or painful "
     "eye examined before using medicated drops.",
     [("American Academy of Ophthalmology – Eye drops", "https://www.aao.org/eye-health/treatments/eye-drops"),
      ("NHS – Conjunctivitis", "https://www.nhs.uk/conditions/conjunctivitis/")]),
    ("How can I protect my eyes every day?",
     "Do not smoke, eat a balanced diet rich in vegetables and fruit, wear UV-blocking sunglasses outdoors, use protective eyewear "
     "for sports and DIY, keep contact lenses clean, manage diabetes and blood pressure, and attend regular eye exams.",
     [("National Eye Institute – Keep your eyes healthy", "https://www.nei.nih.gov/learn-about-eye-health/healthy-vision/keep-eyes-healthy"),
      ("Centers for Disease Control and Prevention – Vision health", "https://www.cdc.gov/vision-health/")]),
]

BLOG = [
    {
        "slug": "20-20-20-digital-eye-strain",
        "title": "Digital eye strain and the 20-20-20 rule",
        "date": "2026-11-10",
        "summary": "Long hours on phones and laptops tire the eyes. Here is what helps, according to eye-health bodies.",
        "body": """
<p>If you work at a computer or spend evenings on a phone, you may have noticed tired, dry or blurry eyes by the end of the day. Eye doctors call this <strong>digital eye strain</strong> (or computer vision syndrome). It is common and uncomfortable, but it is not known to cause lasting damage to the eye.</p>
<h2>Why it happens</h2>
<p>When we look at screens we blink less often, which lets the eye surface dry out. We also hold focus at a near distance for long periods, and glare, poor lighting or an uncorrected prescription make the effort greater.</p>
<h2>What can help</h2>
<ul>
<li><strong>20-20-20 rule:</strong> every 20 minutes, look at something 20 feet (about 6 metres) away for at least 20 seconds.</li>
<li><strong>Blink fully and often</strong>; lubricating drops can help if the eyes feel dry.</li>
<li><strong>Position the screen</strong> slightly below eye level, an arm's length away, and reduce glare from windows and lights.</li>
<li><strong>Check your glasses.</strong> A small uncorrected error can make screen work much more tiring.</li>
</ul>
<h2>When to see a doctor</h2>
<p>If symptoms persist despite breaks, or you get headaches, double vision or eye pain, book an examination to rule out other causes.</p>
""",
        "sources": [
            ("American Academy of Ophthalmology – Computer usage and your eyes", "https://www.aao.org/eye-health/tips-prevention/computer-usage"),
            ("National Eye Institute – Keep your eyes healthy", "https://www.nei.nih.gov/learn-about-eye-health/healthy-vision/keep-eyes-healthy"),
        ],
    },
    {
        "slug": "understanding-cataracts",
        "title": "Understanding cataracts: symptoms and treatment",
        "date": "2026-10-22",
        "summary": "Cataract is the commonest cause of treatable blindness. What it feels like and how it is treated.",
        "body": """
<p>A cataract is a clouding of the eye's natural lens. It usually develops slowly with age, but can also follow injury, long-term steroid use, diabetes or other eye disease. The World Health Organization lists cataract among the leading causes of vision impairment worldwide, and it is highly treatable.</p>
<h2>Common symptoms</h2>
<ul>
<li>Blurred, hazy or dim vision</li>
<li>Glare from headlights or bright light, especially at night</li>
<li>Colours appearing faded or yellowish</li>
<li>Frequent changes in spectacle power</li>
</ul>
<h2>Treatment</h2>
<p>There are no drops or medicines proven to clear a cataract. Early on, stronger glasses and better lighting may be enough. When vision affects daily life, <strong>cataract surgery</strong> removes the cloudy lens and replaces it with a clear intraocular lens. It is one of the most commonly performed and successful operations in medicine, usually done as a day-care procedure.</p>
<h2>Before deciding</h2>
<p>Ask about lens options (monofocal, toric, multifocal), other eye conditions that might affect the result, and what recovery will involve. A proper examination is needed to advise you.</p>
""",
        "sources": [
            ("National Eye Institute – Cataracts", "https://www.nei.nih.gov/learn-about-eye-health/eye-conditions-and-diseases/cataracts"),
            ("NHS – Cataracts", "https://www.nhs.uk/conditions/cataracts/"),
            ("World Health Organization – Blindness and vision impairment", "https://www.who.int/news-room/fact-sheets/detail/blindness-and-visual-impairment"),
        ],
    },
    {
        "slug": "glaucoma-the-silent-thief",
        "title": "Glaucoma: why regular check-ups matter",
        "date": "2026-09-30",
        "summary": "Glaucoma usually has no early symptoms. Know the risk factors and why screening saves sight.",
        "body": """
<p>Glaucoma is a group of conditions that damage the optic nerve, often (but not always) because of raised pressure inside the eye. The commonest type, open-angle glaucoma, causes no pain and no early change in sight, which is why it is often called the "silent thief of sight".</p>
<h2>Who is at higher risk?</h2>
<ul>
<li>Age over 40, and risk rises with age</li>
<li>A close relative with glaucoma</li>
<li>Diabetes, high myopia or past eye injury</li>
<li>Long-term steroid use</li>
</ul>
<h2>How it is found</h2>
<p>An eye doctor measures eye pressure, examines the optic nerve, checks the drainage angle and tests the visual field. Because the loss starts at the edges of vision, people rarely notice until it is advanced.</p>
<h2>Treatment</h2>
<p>Damage cannot be reversed, but treatment aims to lower eye pressure and prevent further loss. This may involve daily eye drops, laser treatment or surgery. Taking drops regularly and attending follow-ups is what protects vision.</p>
<p><strong>Seek urgent care</strong> for sudden severe eye pain with redness, halos around lights, headache and vomiting, which can signal acute angle-closure glaucoma.</p>
""",
        "sources": [
            ("National Eye Institute – Glaucoma", "https://www.nei.nih.gov/learn-about-eye-health/eye-conditions-and-diseases/glaucoma"),
            ("American Academy of Ophthalmology – What is glaucoma?", "https://www.aao.org/eye-health/diseases/what-is-glaucoma"),
            ("NHS – Glaucoma", "https://www.nhs.uk/conditions/glaucoma/"),
        ],
    },
    {
        "slug": "diabetes-and-your-eyes",
        "title": "Diabetes and your eyes: protecting your sight",
        "date": "2026-09-12",
        "summary": "Diabetic retinopathy can be silent until late. Screening and good control prevent most vision loss.",
        "body": """
<p>High blood sugar over time can damage the tiny blood vessels of the retina, the light-sensing layer at the back of the eye. This is <strong>diabetic retinopathy</strong>, a leading cause of vision loss in working-age adults. India has a very large number of people with diabetes, so retinal screening matters.</p>
<h2>Why screening is essential</h2>
<p>Early retinopathy has no symptoms. By the time vision blurs, the disease may already be advanced. A dilated retinal exam can find changes while treatment is most effective.</p>
<h2>What you can do</h2>
<ul>
<li>Have a dilated eye exam at least yearly, or as advised.</li>
<li>Keep blood sugar, blood pressure and cholesterol in the target range set by your physician.</li>
<li>Do not smoke.</li>
<li>Tell your eye doctor if you are planning pregnancy or are pregnant.</li>
</ul>
<h2>Treatment</h2>
<p>Depending on the stage, treatment may include laser, injections into the eye, or surgery. These can slow or stop progression, which is why early detection is so valuable.</p>
""",
        "sources": [
            ("National Eye Institute – Diabetic retinopathy", "https://www.nei.nih.gov/learn-about-eye-health/eye-conditions-and-diseases/diabetic-retinopathy"),
            ("American Academy of Ophthalmology – What is diabetic retinopathy?", "https://www.aao.org/eye-health/diseases/what-is-diabetic-retinopathy"),
            ("NHS – Diabetic eye screening", "https://www.nhs.uk/conditions/diabetic-eye-screening/"),
        ],
    },
    {
        "slug": "childrens-eye-health-and-myopia",
        "title": "Children's eye health and rising myopia",
        "date": "2026-08-25",
        "summary": "Signs parents should watch for, and what is known about slowing short-sightedness in children.",
        "body": """
<p>Children rarely complain about their vision because they assume everyone sees the way they do. Parents and teachers are often the first to notice a problem.</p>
<h2>Signs to watch for</h2>
<ul>
<li>Sitting very close to the television or holding books close</li>
<li>Squinting, tilting the head or covering one eye</li>
<li>Frequent eye rubbing, watering or headaches</li>
<li>An eye that turns in or out</li>
<li>Falling behind in class, especially copying from the board</li>
</ul>
<h2>Lazy eye and squint</h2>
<p>Amblyopia ("lazy eye") develops when the brain favours one eye. It is best treated in early childhood, so early screening matters.</p>
<h2>Myopia (short-sightedness)</h2>
<p>Myopia has become much more common worldwide. Studies link more time outdoors with a lower risk of developing it. For children whose myopia is progressing quickly, an eye doctor may recommend options such as low-dose atropine drops or specially designed spectacle or contact lenses.</p>
<p>A child who needs glasses should have regular follow-up, as the prescription often changes while they grow.</p>
""",
        "sources": [
            ("American Academy of Ophthalmology – Children's eye screening", "https://www.aao.org/eye-health/tips-prevention/children-eye-screening"),
            ("National Eye Institute – Myopia", "https://www.nei.nih.gov/learn-about-eye-health/eye-conditions-and-diseases/nearsightedness-myopia"),
            ("NHS – Lazy eye", "https://www.nhs.uk/conditions/lazy-eye/"),
        ],
    },
]
