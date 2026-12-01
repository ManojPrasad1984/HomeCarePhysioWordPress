# -*- coding: utf-8 -*-
"""All FAQ questions and answers live here. Edit this file, then run:

    python3 tools/build_faq.py

Answers are small bits of HTML (links allowed). Every fact below comes from the
website's own pages (pricing.html, contact.html, service pages). If a price,
phone number or policy changes on the site, change it here too.
"""

PHONE = "0333 339 9024"
PHONE_LINK = "tel:03333399024"
EMAIL = "admin@homecarephysio.co.uk"

COST = ("Your initial home assessment is &pound;120 (up to 60 minutes). Follow-up visits are &pound;110 for 45 minutes "
        "or &pound;120 for 60 minutes, and there are no hidden fees. Packages of 5 or 10 follow-up visits save 5% or 10%. "
        "See our <a href=\"pricing.html\">pricing page</a> for details.")

# ---------------------------------------------------------------- HOME PAGE (8)
HOME = [
 ("What is home physiotherapy and who is it for?",
  "Home physiotherapy means a qualified physiotherapist comes to you, so you don&rsquo;t have to travel to a clinic. "
  "We see adults, older adults, children, people living with neurological conditions, sports people, and anyone "
  "recovering from surgery or a hospital stay."),
 ("What happens at my first visit?",
  "Your first visit is an initial assessment of up to 60 minutes. Your physiotherapist looks at your symptoms, "
  "lifestyle and goals, gives you a diagnosis and treatment plan, and starts hands-on treatment where appropriate. "
  "You leave with a personalised rehabilitation programme, plus advice and education."),
 ("How much does a home physiotherapy visit cost?", COST),
 ("Are your physiotherapists qualified?",
  "Yes. Our team are HCPC and CSP registered physiotherapists with extensive NHS and private healthcare experience."),
 ("Can I use my private health insurance?",
  "We work with major private health insurers, including Allianz, Freedom Health Insurance and Cigna. Cover varies, "
  "so please <a href=\"contact.html\">contact us</a> to discuss your policy or get authorisation before your appointment."),
 ("Do you offer evening and weekend appointments?",
  "Yes. We offer weekday, evening and weekend appointments, and we have no waiting lists, so treatment can fit "
  "around your day."),
 ("Can you treat me at work or in a care home?",
  "Yes. We visit your home, your workplace or a care home. We offer "
  "<a href=\"care-home-physiotherapy.html\">care home physiotherapy</a> for residents and "
  "<a href=\"occupational-health-physiotherapy.html\">occupational health physiotherapy</a> for workplace injuries."),
 ("Which areas do you cover?",
  "We make home visits in the areas shown on the map on our <a href=\"contact.html\">Contact page</a>. "
  "If you can&rsquo;t see your area, call <a href=\"" + PHONE_LINK + "\">" + PHONE + "</a> and we&rsquo;ll check "
  "whether we can visit you."),
]

# ---------------------------------------------------------------- FULL FAQ PAGE
# (id, title, [ (question, answer), ... ])
FULL = [
 ("getting-started", "Getting started", [
  HOME[0], HOME[1],
  ("How do I book a visit?",
   "Call <a href=\"" + PHONE_LINK + "\">" + PHONE + "</a>, email <a href=\"mailto:" + EMAIL + "\">" + EMAIL +
   "</a>, or send an enquiry through the <a href=\"contact.html\">Contact page</a>. One of our friendly team will "
   "arrange your home physiotherapy assessment."),
  ("How long does a visit last?",
   "The initial assessment takes up to 60 minutes. Follow-up visits are either 45 or 60 minutes, so you can choose "
   "the length that suits your treatment."),
  ("How should I prepare for my visit?",
   "Wear comfortable clothing you can move in, and make sure there is a clear space to work in. It also helps to have "
   "details of any diagnosis, scans, medication or surgery to hand, and to think about what you want to achieve. "
   "If you have any questions beforehand, just call us."),
  ("Can children have physiotherapy at home?",
   "Yes. Our <a href=\"home-visits-all-ages.html\">home visit service</a> is designed for people of all ages, including "
   "children who need physiotherapy support."),
  ("Is there a free consultation?",
   "Yes. You can have a free 15-minute triage consultation with one of our physiotherapists. Send us an enquiry, talk "
   "through your problem, and then book an appointment if you would like to go ahead. "
   "<a href=\"contact.html?triage=1#enquiry-form\">Request your free call</a>."),
 ]),
 ("prices-insurance", "Prices and insurance", [
  HOME[2],
  ("What does a follow-up visit cost?",
   "A 45-minute follow-up visit is &pound;110 and a 60-minute follow-up visit is &pound;120. Both include a review of "
   "your progress, ongoing treatment and progression of your rehabilitation programme."),
  ("Do you offer packages?",
   "Yes. Our Road to Recovery packages save you 5% on 5 follow-up appointments and 10% on 10 follow-up appointments. "
   "The 10-appointment package suits ongoing rehabilitation, neurological care or long-term recovery support."),
  ("Are there any hidden fees?",
   "No. Our pricing is clear and straightforward, as shown on the <a href=\"pricing.html\">pricing page</a>."),
  HOME[4],
  ("Do you work with case managers and solicitors?",
   "Yes. We work closely with case managers, solicitors and rehabilitation providers. For bespoke packages, "
   "rehabilitation programmes or service enquiries, call <a href=\"" + PHONE_LINK + "\">" + PHONE + "</a>."),
  ("Do you have a package for joint replacement?",
   "Yes. We offer a lower-priced package of 6 home physiotherapy sessions for recovery after knee, hip, ankle or "
   "shoulder joint replacement, and after spinal surgery. Please <a href=\"contact.html\">contact us</a> for the price."),
  ("What if I am not happy with my first visit?",
   "Your physiotherapist completes your initial assessment. If you or your family are not satisfied with the "
   "assessment or do not like the service, we will provide another physiotherapist for you, at no charge."),
 ]),
 ("treatment-physios", "Our physiotherapists and treatment", [
  HOME[3],
  ("What does &ldquo;team-based rehab&rdquo; mean?",
   "Where appropriate, your treatment plan is developed through case discussions involving our clinical leads, "
   "specialist physiotherapists, independent prescriber and injection therapist, so your care draws on more than one "
   "expert opinion."),
  ("What will my treatment include?",
   "It depends on your condition. Treatment can combine hands-on therapy, exercise therapy, education and ongoing "
   "support. Examples include manual therapy, joint mobilisation, soft tissue techniques, balance and walking "
   "training, and a personalised home exercise programme."),
  ("What conditions do you treat?",
   "We treat joint and muscle pain, back and neck pain, arthritis, shoulder, hip and knee pain, sports injuries, "
   "tendon and ligament injuries, workplace injuries, post-surgical rehabilitation, stroke, Parkinson&rsquo;s disease, "
   "multiple sclerosis, balance problems, falls and mobility difficulties. See all our "
   "<a href=\"services.html\">services</a>."),
  ("Can you help after surgery?",
   "Yes. We support recovery after procedures such as hip, knee, shoulder and spinal surgery, fracture fixation, "
   "tendon and ligament repair, and keyhole surgery. We work with your surgeon and GP when required. Read more about "
   "<a href=\"post-operative-rehabilitation.html\">post-operative rehabilitation</a>."),
  ("Can you help with stroke, Parkinson&rsquo;s or MS?",
   "Yes. Our specialist <a href=\"neurological-physiotherapy.html\">neurological physiotherapy</a> supports people "
   "living with stroke, Parkinson&rsquo;s disease, multiple sclerosis, brain injury, spinal cord injuries and "
   "other neurological conditions, and we give advice to carers as well as patients."),
  ("Can you help if I am unsteady or have had a fall?",
   "Yes. Our <a href=\"falls-prevention-balance.html\">falls prevention and balance programmes</a> include a falls risk "
   "assessment, balance and strength training, and practical advice on walking aids and home safety."),
  ("Will I get exercises to do between visits?",
   "Yes. Your plan can include a personalised home exercise programme, together with advice and education to "
   "help you keep progressing between sessions."),
 ]),
 ("where-when", "Where and when we visit", [
  HOME[7],
  HOME[5],
  ("Do I have to wait to be seen?",
   "No. We have no waiting lists, so you can get fast access to expert physiotherapy when you need it most."),
  HOME[6],
  ("Do I need to travel to a clinic or hospital?",
   "No. Your assessment and treatment take place wherever suits you, whether that is your home, your workplace or "
   "your care home."),
 ]),
]

# ---------------------------------------------------------------- PRICING PAGE (4)
PRICING = [
 FULL[1][2][0], FULL[1][2][2], FULL[1][2][3], FULL[1][2][4],
]

# ---------------------------------------------------------------- SERVICE PAGES
def _cost(name):
    return ("How much does a visit cost?", COST)

SERVICES = {
 "joint-muscle-pain": [
  ("Which joint and muscle problems can you help with?",
   "We treat back and neck pain, shoulder, elbow, wrist and hand pain, hip, knee, ankle and foot pain, arthritis and "
   "joint stiffness, muscle strains and ligament sprains, tendon injuries, sciatica, frozen shoulder, tennis and "
   "golfer&rsquo;s elbow, plantar fasciitis, and postural and movement-related pain."),
  ("What might my treatment include?",
   "Treatment may include hands-on manual therapy, joint mobilisation, soft tissue techniques, therapeutic exercises, "
   "posture and movement education, pain management strategies and a personalised home exercise programme."),
  ("Could other specialists look at my case?",
   "Where appropriate, your case may also be reviewed by our clinical leads, independent prescriber or injection "
   "therapist, so you receive the most effective, evidence-based care."),
  _cost("joint"),
 ],
 "neurological-physiotherapy": [
  ("Which neurological conditions do you support?",
   "We support people with stroke, Parkinson&rsquo;s disease, multiple sclerosis (MS), peripheral neuropathy, brain "
   "injury, spinal cord injuries, functional neurological disorders (FND), vestibular and balance disorders, muscle "
   "weakness, and walking and gait difficulties."),
  ("What might my rehabilitation include?",
   "Treatment may include balance and gait training, strength and mobility exercises, functional rehabilitation, "
   "transfer practice, falls prevention, coordination training, and advice for both patients and carers."),
  ("Do you involve my family and carers?",
   "Yes. We work closely with families, carers and other healthcare professionals to make sure your rehabilitation is "
   "coordinated."),
  _cost("neuro"),
 ],
 "sports-injury-rehabilitation": [
  ("Which sports injuries can you treat?",
   "We treat muscle strains and tears, ligament sprains, tendon injuries and tendinopathy, running injuries, shoulder, "
   "knee, ankle and hip injuries, tennis and golfer&rsquo;s elbow, rotator cuff injuries, Achilles tendon problems, "
   "plantar fasciitis, and overuse and repetitive strain injuries."),
  ("What might my rehabilitation include?",
   "Treatment may include manual therapy, soft tissue techniques, joint mobilisation, strength and conditioning "
   "exercises, flexibility training, movement analysis and sport-specific rehabilitation."),
  ("Can you help me return to sport and avoid re-injury?",
   "Yes. Your programme is tailored to your sport, lifestyle and goals, and wherever possible we also give advice on "
   "injury prevention, training modifications and long-term performance."),
  _cost("sports"),
 ],
 "occupational-health-physiotherapy": [
  ("Which work-related problems can you help with?",
   "We treat back and neck pain, repetitive strain injuries (RSI), shoulder, elbow and wrist pain, manual handling "
   "injuries, postural pain from desk-based work, muscle and joint injuries, and tendon and ligament disorders."),
  ("Can you help me return to work?",
   "Yes. We give guidance on safe return-to-work plans, workplace modifications and ways to reduce the risk of future "
   "injuries. Where appropriate, we work with employers, occupational health teams, insurers and case managers."),
  ("What might my treatment include?",
   "Treatment may include manual therapy, joint mobilisation, soft tissue techniques, therapeutic exercises, posture "
   "correction, ergonomic advice and education on injury prevention."),
  _cost("occ"),
 ],
 "post-operative-rehabilitation": [
  ("Which operations do you provide rehabilitation for?",
   "We support recovery after hip, knee, shoulder, spinal, foot and ankle, and hand and wrist surgery, fracture "
   "fixation and other orthopaedic surgery, tendon and ligament repair, and keyhole (arthroscopic) procedures."),
  ("What might my recovery programme include?",
   "Treatment may include pain management, swelling reduction, joint mobilisation, strength and flexibility "
   "exercises, gait re-education, balance training, stair practice and functional rehabilitation."),
  ("Do you work with my surgeon and GP?",
   "Yes, when required. Our team works closely with your surgeon, GP and other healthcare professionals to keep your "
   "rehabilitation coordinated, and we advise on walking aids, movement techniques and home exercises."),
  ("Is there a package for joint replacement recovery?",
   "Yes. We offer a lower-priced package of 6 home physiotherapy sessions for recovery after knee, hip, ankle or "
   "shoulder joint replacement, and after spinal surgery. Please <a href=\"contact.html\">contact us</a> for the price."),
  _cost("post"),
 ],
 "falls-prevention-balance": [
  ("Who should have a falls and balance assessment?",
   "Anyone who has had a fall, feels unsteady on their feet, or has noticed changes in their balance. Early "
   "physiotherapy can help reduce your risk of future falls and improve your confidence."),
  ("What will my falls prevention programme include?",
   "It may include a falls risk assessment, balance and coordination training, strength and flexibility exercises, "
   "walking re-education, functional mobility training, stair and transfer practice, and a personalised home "
   "exercise programme."),
  ("Can you help make my home safer?",
   "Yes. We give practical advice on walking aids and on reducing hazards at home, so you can move around with more "
   "confidence."),
  _cost("falls"),
 ],
 "mobility-walking-rehabilitation": [
  ("Who is mobility and walking rehabilitation for?",
   "It is for people whose mobility has been affected by surgery, injury, illness, ageing, neurological conditions or "
   "a long hospital stay, including difficulty walking, climbing stairs, or getting around after hospital discharge."),
  ("What might my rehabilitation include?",
   "Treatment may include strength and flexibility exercises, gait (walking) re-education, balance training, "
   "functional mobility practice, stair training, transfer techniques and a personalised home exercise programme."),
  ("Can you help me use a walking aid?",
   "Yes. We help with the safe use of walking aids, including sticks, crutches and walking frames, and give advice on "
   "pacing and energy conservation."),
  _cost("mob"),
 ],
 "care-home-physiotherapy": [
  ("Which care homes and residents do you help?",
   "We provide physiotherapy for residents in residential and nursing care homes, including help with reduced "
   "mobility, falls, muscle weakness, joint pain and arthritis, recovery after surgery or illness, stroke, "
   "Parkinson&rsquo;s disease and MS."),
  ("What might treatment include?",
   "Treatment may include hands-on therapy, strength and balance exercises, walking and mobility training, transfer "
   "practice, flexibility exercises, pain management techniques and personalised exercise programmes."),
  ("Do you involve care home staff and families?",
   "Yes. We work closely with residents, families, carers and care home staff, and give education and practical advice "
   "to staff and families to support ongoing rehabilitation and safe mobility."),
  _cost("care"),
 ],
 "home-visits-all-ages": [
  ("Is home physiotherapy right for me?",
   "It is ideal if you find clinic visits difficult, prefer the convenience of treatment at home, or benefit from "
   "rehabilitation in your own environment, where everyday challenges can be addressed."),
  ("Who do you see?",
   "We see adults recovering from injury or surgery, older adults with mobility and balance difficulties, children "
   "who need physiotherapy support, people living with neurological conditions, people with joint and muscle pain, "
   "sports people, and anyone needing rehabilitation after hospital discharge."),
  ("What happens during a home visit?",
   "Your physiotherapist completes a detailed assessment, learns your goals and creates a personalised treatment plan. "
   "Treatment may include hands-on therapy, rehabilitation exercises, mobility training, pain management strategies, "
   "movement advice and education to help you keep progressing between sessions."),
  _cost("home"),
 ],
}
