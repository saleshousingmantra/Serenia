#!/usr/bin/env python3
"""Adds real, fact-bound sections to thin guide pages (500+ words target from the checklists). Idempotent: the block is wrapped in
<!--ext-->...<!--/ext--> and replaced on each run. Run it AFTER retrofit.py (retrofit.py calls it at the end), so regenerated pages keep it.
Nothing here states a price, date or number that is not already on the site; computed figures are labelled as our arithmetic."""
import os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EXTRA = {}


def ul(items):
    return "<ul>" + "".join(f"<li>{i}</li>" for i in items) + "</ul>"


def ol(items):
    return "<ol>" + "".join(f"<li>{i}</li>" for i in items) + "</ol>"


EXTRA["blog/serenia/serenia-amenities"] = """
<h2 id="how-to-rank-amenities">How to rank the amenities for your household</h2>
<p>An 18-item list does not mean 18 equal benefits. Start with the five you expect to use every week, such as the swimming pool, the gym, the jogging track, the children's play area and the podium garden, and ask about those first. A household with young children will care most about the play area and the pool; a working couple may value the co-working lounge and the gym; senior residents will look at the gazebo, the sit-out and the walking track.</p>
<h2 id="running-costs">Amenities cost money to run</h2>
<p>A swimming pool needs filtration and cleaning, a clubhouse needs staff and power, and lifts and security need servicing. These running costs are normally recovered through monthly maintenance, so a township with many amenities can have higher maintenance than a simple building. Ask what the monthly charge per sq ft is likely to be, what it covers and how much deposit is taken. The page above says power backup covers common areas, so ask what that means for lifts, lighting and pumps, and whether flats are covered.</p>
<h2 id="phase-and-location">When and where</h2>
""" + ul(["Which amenities are ready at possession and which come later in the township's phases?", "How far is the swimming pool and clubhouse from the tower you are considering?", "Is the podium garden open to every tower or reserved for residents of one?", "Who decides the timings and rules, and how are they changed once the society is formed?"]) + """
<h2 id="check-on-site">Check them on a visit</h2>
<p>Ask to see the amenity plan, and compare it with what is built on site. Look at the shade over play areas, the surface of the jogging track, the number of seats in the gazebo and the ventilation of the gym. Renders show the finished project, so ask what is complete and what is still to come, and note the answers in writing.</p>"""

EXTRA["blog/serenia/serenia-rera-details"] = """
<h2 id="what-to-read">What to read once you open the registration</h2>
<p>The registration page holds more than a number. Take ten minutes to read each of the following, and write down anything that differs from what the sales team told you:</p>
""" + ol(["The promoter's name and whether it matches the name on the brochure and the agreement.", "The project address and the number of towers and units registered. The township is described as 10 acres with 9 towers and 1,800 residences; check how many of these the registration covers, because large townships are often registered in phases.", "The proposed completion date and any extension recorded against it.", "The carpet areas registered for each home type, compared with the figures on the floor plans page (674 to 678 sq ft for the 2 BHK and 956 to 962 sq ft for the 3 BHK).", "The designated bank account for the project, which is where your instalments should be paid.", "Any complaints, orders or updates recorded against the project."]) + """
<h2 id="phases">Phases and towers</h2>
<p>The page above names C Tower, which offers the Simplex homes. Ask whether the registration number applies to C Tower specifically or to a wider phase, and whether the homes you are considering are covered by it. If a tower has a separate registration, you should hold that number, not only the township's.</p>
<h2 id="between-registration-and-agreement">From registration to agreement</h2>
<p>Before you sign the agreement for sale, check that the area, price, payment schedule, possession date and amenities in it match the registration and the price sheet. Ask a lawyer to read it with you. A RERA registration puts the promoter's declared plan on record and gives you a document to hold the promoter to, but it does not guarantee delivery.</p>
<h2 id="questions">Questions to ask</h2>
""" + ul(["Can I have a copy of the registration certificate and the latest update?", "What is the declared possession date, and has it been extended?", "Which bank account will receive my instalments?"])

EXTRA["blog/serenia/serenia-kiwale-overview"] = """
<h2 id="reading-the-numbers">What the numbers tell you</h2>
<p>A 10-acre township with 9 towers and 1,800 residences works out to an average of about 200 homes a tower (our arithmetic on the project's own figures, so treat it as a rough average). That is a large community, which supports a clubhouse, a pool and a podium garden but also means shared lifts, parking and amenities at busy hours. Ask how many homes each wing has and how many lifts serve it.</p>
<h2 id="homes">Choosing between the home types</h2>
""" + ul(["<strong>2 BHK (674 to 678 sq ft carpet):</strong> suits a couple or a small family and the lowest entry package of about ₹95 lakh (indicative).", "<strong>3 BHK (956 to 962 sq ft carpet):</strong> suits families with children or a parent living with them.", "<strong>2+2 and 3+3 Simplex in C Tower:</strong> single-level homes with extra rooms for large or joint families; details are shared by the relationship manager. Read <a href='/blog/buying-guides/what-is-a-simplex-home/'>what a Simplex home is</a>."]) + """
<h2 id="location-in-practice">Location in practice</h2>
<p>The overview places Serenia at the Pune end of the Mumbai-Pune Expressway, close to Ravet, Akurdi and Dehu Road. Test the routes you will actually use, such as the commute to work, the school run and the trip to a hospital, on a live map at your own hours. Distances on a map do not equal travel times in Pune traffic.</p>
<h2 id="before-you-visit">Before you visit</h2>
<p>Read the <a href="/blog/serenia/serenia-price-list/">price list</a> and the <a href="/blog/serenia/serenia-rera-details/">RERA details</a>, decide which home type you want, and note three questions to ask. A site visit is more useful when you arrive with specific questions than with general curiosity. See also the <a href="/serenia-site-visit-guide/">site visit guide</a>.</p>"""

EXTRA["blog/serenia/serenia-floor-plans"] = """
<h2 id="reading-areas">Carpet area versus total area</h2>
<p>The table above gives a total area that includes the balcony and a carpet area that is the usable floor inside the home. For the 2 BHK the difference is about 72 sq ft (746 minus 674), roughly a tenth of the total; for the 3 BHK it is about 80 sq ft (1,036 minus 956). These are our arithmetic on the printed figures. When you compare Serenia with another project, compare carpet area to carpet area, because a headline size that includes balconies makes a home look larger.</p>
<h2 id="using-a-plan">Reading a plan in five steps</h2>
""" + ol(["Find the unit number and the area table so you know which home the drawing is.", "Walk in from the entrance and see what you meet first.", "Mark the position of doors and windows and check that bedroom doors and bathroom doors do not clash.", "Look at where the kitchen platform and the utility area sit.", "Place your largest furniture on the plan at the same scale."]) + """
<h2 id="which-plan">Which household each plan suits</h2>
<p>The 2 BHK plans suit couples and small families who want a compact home and a lower package. The 3 BHK plans suit households that need a third room for children, parents or a study. The Simplex homes in C Tower are for large or joint families. If you cannot decide, read <a href="/blog/serenia/serenia-which-floor-plan-to-choose/">how to choose between the six plans</a> and the room-by-room guides for the <a href="/blog/serenia/serenia-2-bhk-floor-plans-room-sizes/">2 BHK</a> and <a href="/blog/serenia/serenia-3-bhk-floor-plans-room-sizes/">3 BHK</a>.</p>
<h2 id="plan-questions">Questions to ask about your plan</h2>
""" + ul(["Is the plan I was shown the exact layout of my flat, and does it mirror in the next wing?", "Which floors and towers have this plan?", "Are there columns or ducts that the drawing does not show?", "Which direction do the living room and balcony face?"])

EXTRA["blog/serenia/serenia-price-list"] = """
<h2 id="package-meaning">What an all-inclusive package should include</h2>
<p>The table lists an all-inclusive package for the 2 BHK and 3 BHK, with covered parking counted separately in the last column. Ask the sales team to say in writing what the package covers: the base price, parking, stamp duty, registration, GST, club charges and maintenance deposit. A package that looks lower may leave out items that another project includes, so list every line before you compare.</p>
<h2 id="quick-per-sqft">A quick sense of rate per sq ft of carpet</h2>
<p>The flats-in-Pune page works out the rate per sq ft of carpet area on the listed packages: roughly ₹14,090 to ₹14,750 for the 2 BHK and ₹14,120 to ₹14,550 for the 3 BHK (our arithmetic on indicative prices). Use these only to compare with other projects on the same basis, because they depend on what the package includes. The <a href="/blog/buying-guides/serenia-price-per-sq-ft-explained/">price per sq ft guide</a> goes deeper.</p>
<h2 id="payment">Payment and loan planning</h2>
""" + ul(["Ask for the payment schedule and what the EOI adjusts against.", "Check which banks have approved the project.", "Use the <a href='/home-loan-emi-calculator/'>EMI calculator</a> to test the monthly amount.", "Keep a reserve for charges that fall due at possession."]) + """
<h2 id="written-sheet">Get the sheet in writing</h2>
<p>Ask for a written price sheet with the unit number, floor, area and every charge. If a figure changes between conversations, ask for the reason in writing. Prices are indicative and subject to change.</p>"""

EXTRA["blog/locality/it-parks-and-jobs-near-kiwale"] = """
<h2 id="test-commute">Test the commute before you commit</h2>
<p>Distances such as 8 to 10 km to Hinjewadi say little about how long the trip takes. Pick the hour you would really leave, open Google Maps from Mukai Chowk and note the time on three different weekdays. Repeat in the evening, because the return journey is often slower than the morning one. Write the numbers down and compare them with your current commute.</p>
<h2 id="two-earners">If two people commute</h2>
<p>Many households have two workplaces in two directions. Plot both, then ask which of the two routes depends on the expressway side and which on the BRTS road side. A home that is good for one workplace and poor for the other may not be the best choice for the household, so decide which commute you are willing to lengthen.</p>
<h2 id="employer-questions">Questions for your employer</h2>
""" + ul(["Does the company run shuttles, and do they pass Ravet or Kiwale?", "Is hybrid work available, and how many office days a week should you plan for?", "Are there plans to move the office, which would change the whole calculation?"]) + """
<h2 id="beyond-commute">Beyond the commute</h2>
<p>A job nearby also affects resale and rental demand, because tenants and buyers who work in the same belts look at similar areas. This guide lists hubs from public listings, so confirm current employers and routes yourself. Read the <a href="/blog/locality/roads-and-transport-in-kiwale/">roads and transport guide</a> for the stations and road links, and the <a href="/blog/serenia/serenia-kiwale-overview/">project overview</a> for the homes.</p>"""

EXTRA["blog/locality/shopping-and-malls-near-kiwale"] = """
<h2 id="weekly-routine">Match the places to your routine</h2>
<p>Think about what you buy and how often. Daily needs such as milk and vegetables are best found within a few minutes of home, while a mall is a weekend trip. The page above lists D-Mart in Ravet for groceries and Elpro City Square Mall in Chinchwad as a larger option, with other malls and market complexes listed near Kiwale. Check which one is on your usual route home from work, because a shop on the way costs no extra trip.</p>
<h2 id="check-before-going">What to check before relying on a place</h2>
""" + ul(["Opening hours, including Sunday and holiday hours.", "Parking and whether it is free or paid.", "Whether the brands you need are present now, since store lists change.", "Home delivery, which can reduce how much you need to be close to a store."]) + """
<h2 id="inside-township">What the township itself offers</h2>
<p>A large township may include some retail within its own plan. Ask the sales team in writing what is planned inside Serenia, when it will open and whether it is part of the possession date, rather than assuming a convenience store will be available from day one. The <a href="/blog/serenia/serenia-amenities/">amenities page</a> lists what the project itself includes.</p>
<h2 id="live-routes">Use live routes</h2>
<p>The Directions links open a live route from Mukai Chowk. Open them at the time you would travel and note the minutes. A short distance that takes twenty minutes in traffic may be worse than a longer one on a clear road.</p>"""

EXTRA["blog/locality/roads-and-transport-in-kiwale"] = """
<h2 id="daily-use">How you would use each option</h2>
<p>The page above lists roads, buses, three railway stations and a metro station about 10 km away. Think about which you would use. A road commute depends on traffic and parking at the other end, a bus depends on routes and timings from the Mukai Chowk terminal, and a train depends on how you get to the station and from it. Most households use a mix, so check each leg.</p>
<h2 id="first-and-last-mile">Remember the first and last mile</h2>
<p>A station 3 to 6 km away is not the same as a station you can walk to. Count the time to reach it by auto, bus or your own vehicle, the parking if you drive, and the walk at the far end. Do this for Dehu Road, Akurdi and Chinchwad and compare the total, not only the distance.</p>
<h2 id="road-questions">Questions to settle on site</h2>
""" + ul(["How does the access road to the tower join the main road, and how wide is it?", "What is the traffic like at the junction near Mukai Chowk at 9 am and 6 pm?", "Where do autos and shared vehicles wait, and are they easy to get at night?", "Which bus routes serve the terminal and how often do they run?"]) + """
<h2 id="official-sources">Confirm plans with official sources</h2>
<p>Metro and BRTS projects change over time, so rely on announcements from PMRDA, PCMC or Pune Metro rather than on a sales brochure. Planned links can add convenience, but only what is open today counts when you move in. See the <a href="/blog/locality/it-parks-and-jobs-near-kiwale/">IT parks guide</a> for the main workplaces.</p>"""

EXTRA["blog/locality/hospitals-near-kiwale"] = """
<h2 id="two-levels">Plan for two levels of care</h2>
<p>Separate everyday care from emergencies. A nearby clinic or maternity centre is useful for fevers, vaccinations and routine visits, while a hospital with an intensive care unit matters for serious events. The page above lists hospitals and clinics in Kiwale and Ravet, and says larger hospitals are reachable in Pimpri-Chinchwad and Pune. Decide which hospital your family would go to in an emergency before you need it.</p>
<h2 id="household-needs">Think about who lives in the home</h2>
<p>A household with young children will care about paediatric cover and a maternity centre, and one with older parents will care about cardiac care and a reliable ambulance. A person with a chronic condition may already have a preferred hospital, so check the route and the time to it from Mukai Chowk at different hours.</p>
<h2 id="paperwork">Keep the paperwork ready</h2>
""" + ul(["Note which hospitals accept your health insurance for cashless claims.", "Save the numbers of the hospital, the ambulance and your family doctor on every phone in the house.", "Keep medical records and insurance cards together in one place.", "Ask the society how an ambulance gets access to the tower at night."]) + """
<h2 id="verify-by-phone">Verify by phone</h2>
<p>Listings show that a place exists, not that it offers the service you need. Call and ask about emergency hours, specialists and fees. See the <a href="/blog/locality/roads-and-transport-in-kiwale/">roads and transport guide</a> for routes.</p>"""

EXTRA["blog/locality/schools-and-colleges-near-kiwale"] = """
<h2 id="shortlist">Build a shortlist in three steps</h2>
""" + ol(["Decide the board you want (CBSE, ICSE, State or international) and the grades you need.", "Mark each school on a map and check the route at school-run hours, not only the distance.", "Call or visit and ask about the fee, the admission process, the bus and the waiting list."]) + """
<h2 id="admission-timing">Admission timing</h2>
<p>Admission dates, age cut-offs and fees change each year and differ between schools, so ask each school office for the current rules. Do this before you book a home if schooling is the main reason for the move, because a seat is not guaranteed by living nearby.</p>
<h2 id="visit-questions">What to see on a visit</h2>
""" + ul(["Classrooms, playground and sports facilities.", "The way children are dropped and collected, and the safety of that area.", "Bus routes and timings from Kiwale, and the cost of the service.", "The school's teaching approach and how it communicates with parents."]) + """
<h2 id="younger-children">Preschool and daycare</h2>
<p>For younger children the listing includes preschools and daycare centres in Kiwale, Ravet Road and Adarsh Nagar. Look at the staff to child ratio, the hours and what happens when a child is unwell. Read the <a href="/blog/locality/kiwale-locality-overview/">locality overview</a> for the wider area.</p>"""

EXTRA["blog/buying-guides/what-is-eoi-in-real-estate"] = """
<h2 id="eoi-vs-booking">EOI compared with a booking</h2>
<p>An EOI is an early registration of interest. A booking is a commitment to a particular unit at an agreed price with a payment schedule, and it is followed by an agreement for sale. Terms for each differ, so read the document you sign and do not rely on what the word means in general. If the form calls a payment a booking, treat it as one.</p>
<h2 id="documents">Documents to ask for</h2>
""" + ul(["A receipt that states the amount, the purpose and the date.", "Written refund terms, including any deduction and the time taken to refund.", "A price sheet that shows what the all-inclusive package covers.", "The RERA registration number, which you can check on the state RERA website."]) + """
<h2 id="risks">Common risks to avoid</h2>
<p>Do not pay under pressure of a deadline, and do not pay in cash. Do not assume that an EOI gives you a particular floor or tower unless it is written. If the terms are unclear, ask for them in an email so you have a record. A refundable EOI is lower risk than a non-refundable one, so ask which it is.</p>
<h2 id="next-steps">After the EOI</h2>
<p>Use the time to compare unit options, test your loan eligibility and read the <a href="/blog/serenia/serenia-rera-details/">RERA details</a>. Check the <a href="/blog/serenia/serenia-price-list/">price list</a> and plan your payments with the <a href="/home-loan-emi-calculator/">EMI calculator</a>.</p>"""

EXTRA["blog/buying-guides/what-is-a-simplex-home"] = """
<h2 id="who-suits">Who a Simplex suits</h2>
<p>A Simplex suits a large or joint family that wants separate floors for different generations, or a household that works from home and wants distance between work and living areas. It is less suited to someone who wants a compact home at a low package, for which the 2 BHK or 3 BHK is the better fit.</p>
<h2 id="questions-to-ask">Questions to ask about a Simplex</h2>
""" + ul(["Which two levels does the unit sit on, and where is the staircase?", "How are the lifts arranged, and which level does the entrance open onto?", "What is the carpet area of each level and of the whole home?", "How many parking spaces come with the unit?", "Is there a balcony or terrace on each level?"]) + """
<h2 id="daily-living">Daily living in two levels</h2>
<p>An internal staircase is a good feature for privacy and a hazard for small children and older people, so think about how everyone in the house will use it. Think also about cleaning, air flow and where the family gathers. Plan furniture for each level separately, using the plan the sales team gives you.</p>
<h2 id="on-request">Details are on request</h2>
<p>The table above shows that area, price and parking for the Simplex are shared by the relationship manager. Ask for them in writing and compare with the <a href="/blog/serenia/serenia-floor-plans/">standard floor plans</a>.</p>"""

EXTRA["total-flat-cost-calculator"] = """
<h2 id="how-to-use">How to use the calculator step by step</h2>
""" + ol(["Get the cost sheet for the exact unit in writing.", "Type each line into its own field and leave a field empty if it does not apply.", "Check the carpet area so that the per sq ft figure is calculated on carpet area.", "Compare the total with your budget and with the loan amount you can raise."]) + """
<h2 id="why-total">Why the total matters more than the base price</h2>
<p>A lower base price can hide higher parking, club or deposit charges, while a higher one may include them. Adding every line gives a total payable that you can compare across projects. Dividing the total by carpet area gives a rate per sq ft that is easier to compare than a headline rate.</p>
<h2 id="costs-after">Costs that come after possession</h2>
<p>The calculator covers the payments to the developer and the government. Plan separately for interiors, moving, furniture, and the monthly maintenance. If you are taking a loan, remember to include processing fees. Keep a reserve, because small costs add up quickly after you move in.</p>
<h2 id="verify">Verify the figures</h2>
<p>Stamp duty, registration and GST rates change, so confirm current figures with a registered professional or the official source. The result of this calculator is arithmetic on the numbers you type, not a quotation. Use the <a href="/home-loan-emi-calculator/">EMI calculator</a> next and read the <a href="/blog/serenia/serenia-price-list/">price list</a>.</p>"""

EXTRA["home-loan-emi-calculator"] = """
<h2 id="example">A worked example</h2>
<p>As our own illustration, take a loan of ₹80 lakh at 9% a year for 20 years. The monthly rate is 0.75% and there are 240 instalments, which gives an EMI of about ₹71,980 using the formula above. Over 20 years you would pay about ₹1.73 crore in total, so about ₹93 lakh of it is interest. These numbers are an illustration, not an offer, and your bank's figures will differ.</p>
<h2 id="tenure">What tenure does</h2>
<p>A longer tenure lowers the EMI but raises the total interest, and a shorter tenure does the reverse. Try the same loan at 15, 20 and 25 years and see where the EMI becomes comfortable without making the total too large. Part prepayment during the loan can cut interest, so ask whether your bank charges for it.</p>
<h2 id="rate-change">What a rate change does</h2>
<p>On a floating-rate loan the rate can move. Test the EMI at a rate one or two points higher than today and check that you can still pay it. If you cannot, borrow less or make a larger down payment.</p>
<h2 id="beyond-emi">Beyond the EMI</h2>
<p>The EMI is only part of the monthly cost, because maintenance, parking and utilities come on top. Read the <a href="/home-loan-checklist-for-new-flat/">home loan checklist</a> and the <a href="/total-flat-cost-calculator/">total cost calculator</a>, and see <a href="/blog/buying-guides/serenia-home-loan-emi-examples/">EMI examples for the Serenia price points</a>.</p>"""

EXTRA["home-loan-checklist-for-new-flat"] = """
<h2 id="sequence">A sensible sequence</h2>
""" + ol(["Check your credit score and clear any overdue dues.", "Ask two or three banks for in-principle eligibility.", "Choose the home and confirm that the project is approved by your bank.", "Pay the token only after you have the cost sheet and refund terms.", "Sign the agreement after a lawyer has read it, then submit the loan papers.", "Track each disbursement against the construction stage."]) + """
<h2 id="common-mistakes">Common mistakes</h2>
""" + ul(["Taking the maximum loan the bank offers instead of the amount you can service comfortably.", "Ignoring the processing fee and the prepayment terms when comparing rates.", "Forgetting that rent and EMI may overlap if possession is delayed.", "Not reading the sanction letter before accepting it."]) + """
<h2 id="after">After you get the loan</h2>
<p>Keep copies of every sanction letter, receipt and statement. Set a reminder for the rate review and for the date when the full EMI starts. Test your numbers on the <a href="/home-loan-emi-calculator/">EMI calculator</a> and read the <a href="/total-flat-cost-calculator/">total cost calculator</a> for the other costs.</p>"""

EXTRA["serenia-site-visit-guide"] = """
<h2 id="after-visit">After the visit</h2>
<p>Within a day, write down what you saw, what you were told and what you still need. Compare the cost sheet with the <a href="/blog/serenia/serenia-price-list/">price list</a>, the plan with the <a href="/blog/serenia/serenia-floor-plans/">floor plans</a> and the registration with the <a href="/blog/serenia/serenia-rera-details/">RERA details</a>. Anything you cannot match is a question for the sales team.</p>
<h2 id="what-to-carry">What to carry</h2>
""" + ul(["A notebook or phone for notes and photographs.", "Your budget and your approximate loan eligibility.", "A measuring tape or the dimensions of your main furniture.", "A list of the ten questions above, printed."]) + """
<h2 id="second-visit">Why a second visit helps</h2>
<p>A first visit is often guided and rushed. A second visit at a different hour, such as an evening or a weekend, shows traffic, noise and light as you would live with them. Walk the route to the nearest bus stop or shop, and stand at the junction near Mukai Chowk at rush hour.</p>"""

EXTRA["serenia-location-map"] = """
<h2 id="landmarks">Landmarks to anchor your search</h2>
<p>Use Mukai Chowk as your starting point and look at the five places linked above: Ravet, Hinjewadi IT Park, Dehu Road and Akurdi stations. Save them to one map list so you can compare time to each on the same day. The <a href="/blog/locality/kiwale-locality-overview/">locality overview</a> gives approximate distances, and the map gives the live time.</p>
<h2 id="walk-the-area">Walk the area</h2>
""" + ul(["Walk from the site entrance to the nearest shop and bus stop.", "Note street lighting, footpaths and crossings.", "Look at what is being built on the plots next door.", "Stand at the junction at rush hour and watch how traffic moves."]) + """
<h2 id="ask-residents">Ask people who already live nearby</h2>
<p>Residents of nearby buildings can tell you about water supply, power cuts, flooding in the monsoon and noise. Their answers are more useful than any map. Take notes and compare with what the sales team says.</p>"""

EXTRA["serenia-brochure"] = """
<h2 id="read-in-order">Read the brochure in this order</h2>
""" + ol(["The disclaimer, to see what the developer does not promise.", "The area table, to see which areas are carpet and which are total.", "The amenity list, to see which are marked as later phases.", "The specifications, to see brand names or only categories.", "The RERA number, which you should check on the official site."]) + """
<h2 id="brochure-vs-agreement">Brochure versus agreement</h2>
<p>A brochure is marketing material. The agreement for sale is the document that binds both sides, so every figure you care about, such as area, parking, amenities and possession, should appear in the agreement. Compare the two line by line before signing.</p>
<h2 id="save">Keep a dated copy</h2>
<p>Save the version you received and note the date. If a later version changes a number, you can ask why. Read the <a href="/blog/serenia/serenia-price-list/">price list</a> and the <a href="/blog/serenia/serenia-floor-plans/">floor plans</a> alongside it.</p>"""

EXTRA["serenia-possession-date"] = """
<h2 id="tower-wise">Tower-wise dates</h2>
<p>In a township with several towers, completion usually happens tower by tower. Ask for the declared date of the tower you are considering, not only the project. If the registration covers a phase, ask which towers it includes and what the schedule is for the rest.</p>
<h2 id="what-to-request">What to request in writing</h2>
""" + ul(["The declared possession date and any extension recorded.", "The compensation clause for delay in the agreement.", "The expected date of the occupation certificate.", "The amenities that will be ready at handover."]) + """
<h2 id="plan-buffer">Plan a buffer</h2>
<p>Plan finances as if possession could be later than declared. Keep rent money for extra months and avoid ending your current lease too early. See the <a href="/blog/serenia/serenia-rera-details/">RERA details</a> and the <a href="/home-loan-checklist-for-new-flat/">loan checklist</a>.</p>"""

EXTRA["serenia-reviews-is-it-worth-buying"] = """
<h2 id="scorecard">Make a simple scorecard</h2>
<p>Score each project on the same points: verifiable RERA registration, total cost per sq ft of carpet area, location for your commute, amenities ready at handover, developer record, and clarity of the agreement. Give each a score from 1 to 5 and add them up. The numbers are yours, so adjust the weights to what matters to your household.</p>
<h2 id="where-to-look">Where to look for information</h2>
""" + ul(["The MahaRERA website for registration, updates and complaints.", "Completed projects by the same developer, visited in person.", "Residents of nearby buildings and local brokers who are not tied to one project.", "Court and consumer forum records, which a lawyer can search for you."]) + """
<h2 id="no-verdict">We do not give a verdict</h2>
<p>Whether a project is worth buying depends on your budget, your timeline and your risk appetite, so we do not claim to know. The guide above and the <a href="/serenia-possession-date/">possession date guide</a> help you form your own view.</p>"""

EXTRA["blog/buying-guides/2-bhk-vs-3-bhk"] = """
<h2 id="five-years">Think five years ahead</h2>
<p>List who will live in the home in five years. If a child is likely to need a room, or a parent may move in, a 3 BHK avoids a second move and a second round of costs. If the household is stable, a 2 BHK keeps the loan lower and the EMI lighter. Both have the same carpet area logic, so compare per sq ft of carpet area as well as the total.</p>
<h2 id="affordability">Test affordability, not eligibility</h2>
<p>A bank may offer more than you can comfortably repay. Use the <a href="/home-loan-emi-calculator/">EMI calculator</a> for both options and see what share of your income the EMI takes. Keep a reserve for maintenance and a period without income.</p>
<h2 id="if-undecided">If you are still undecided</h2>
<p>Visit both layouts, stand in the rooms and picture your daily routine. Read the room-by-room guides for the <a href="/blog/serenia/serenia-2-bhk-floor-plans-room-sizes/">2 BHK</a> and <a href="/blog/serenia/serenia-3-bhk-floor-plans-room-sizes/">3 BHK</a>, and see the <a href="/blog/buying-guides/what-is-a-simplex-home/">Simplex guide</a> for a larger format.</p>"""

EXTRA["carpet-area-vs-built-up-vs-super-built-up"] = """
<h2 id="worked-compare">A quick comparison method</h2>
<p>Take two offers. For each, divide the total payable by the carpet area on the agreement. The lower figure gives more usable space for the money. Do not use the super built-up area, because its share of common areas differs between projects. On the Serenia plans the printed total areas include a balcony, which is why the carpet figures are lower.</p>
<h2 id="rera-carpet">The RERA carpet area</h2>
<p>RERA defines carpet area as the net usable floor area, so a registered project should give the carpet area for each unit. Ask for the figure in the agreement and compare it with the brochure. If they differ, ask which is final.</p>
<h2 id="next">Next steps</h2>
<p>See the <a href="/blog/serenia/serenia-floor-plans/">floor plans</a> and the <a href="/total-flat-cost-calculator/">total cost calculator</a>.</p>"""

for _slug, _t in {
 "flats-in-kiwale": "Kiwale",
 "flats-in-pune": "Pune",
 "flats-under-1-crore-in-kiwale": "a budget under ₹1 crore",
 "flats-under-1-4-crore-in-kiwale": "a budget under ₹1.4 crore",
}.items():
    EXTRA[_slug] = """
<h2 id="shortlist-method">A shortlist method for """ + _t + """</h2>
""" + ol(["Write your budget as a total payable figure, not a base price.", "List the carpet area you need and the number of bedrooms.", "Mark the three places you travel to most and test each route at your usual hour.", "Ask each project for a written cost sheet and compare the total per sq ft of carpet area.", "Visit your two best options twice, once with the sales team and once without."]) + """
<h2 id="before-paying">Before paying anything</h2>
<p>Verify the RERA registration, read the draft agreement and ask for refund terms in writing. A token paid in a hurry is the most common cause of regret, so take a day to decide. Use the <a href="/home-loan-emi-calculator/">EMI calculator</a> to check the monthly amount and the <a href="/serenia-site-visit-guide/">site visit guide</a> for questions.</p>"""

EXTRA["blog/locality/kiwale-locality-overview"] = """
<h2 id="who-it-suits">Who the location suits</h2>
<p>Kiwale suits households that work in Pimpri-Chinchwad, Hinjewadi or Talawade, or who travel on the expressway, because of its position at the Pune end of the Mumbai-Pune Expressway. It may suit less well anyone who needs to reach the centre of Pune daily, since the listings put it about 23 km away. Decide with your own commute in mind.</p>
<h2 id="visit-checklist">What to do on a locality visit</h2>
""" + ul(["Drive from Mukai Chowk to your workplace at your usual hour.", "Visit a school, a clinic and a grocery shop you would use.", "Ask residents about water supply and power cuts.", "Check how the area looks at night and on a weekend."]) + """
<h2 id="more-guides">More about the area</h2>
<p>Read the guides to <a href="/blog/locality/schools-and-colleges-near-kiwale/">schools</a>, <a href="/blog/locality/hospitals-near-kiwale/">hospitals</a>, <a href="/blog/locality/shopping-and-malls-near-kiwale/">shopping</a>, <a href="/blog/locality/roads-and-transport-in-kiwale/">roads and transport</a> and <a href="/blog/locality/it-parks-and-jobs-near-kiwale/">IT parks</a>.</p>"""

for _slug, _blk in {
 "blog/locality/it-parks-and-jobs-near-kiwale": """
<h2 id="shuttle-check">Look beyond the main hubs</h2>
<p>Listings name Hinjewadi, Talawade and the Pimpri-Chinchwad industrial belt, but many jobs sit elsewhere. If your workplace is not on the list, test its route directly and ask colleagues who live nearby how they travel. A good local tip, such as an alternative road, often matters more than the distance on a map.</p>""",
 "blog/serenia/serenia-kiwale-overview": """
<h2 id="documents-to-ask">Documents to ask for</h2>
<p>Ask for the RERA certificate, the approved plan, the price sheet with every charge, the draft agreement and the payment schedule. Keep them together in one folder and read them with a lawyer before paying a large amount. The <a href="/blog/buying-guides/what-is-eoi-in-real-estate/">EOI guide</a> explains the early steps.</p>""",
 "blog/locality/shopping-and-malls-near-kiwale": """
<h2 id="delivery-and-online">Delivery changes the picture</h2>
<p>Many households buy groceries and household items through delivery apps, which reduces how much a nearby store matters. Check which apps deliver to the address at the time you visit, and at what hours, because coverage varies.</p>""",
}.items():
    EXTRA[_slug] = EXTRA[_slug] + _blk

EXTRA["total-flat-cost-calculator"] += """
<h2 id="example-sheet">An example of how to fill it</h2>
<p>Suppose a cost sheet shows a base price, a floor rise, one parking space, club charges, stamp duty, registration, GST and a maintenance deposit. Type each into its own field exactly as printed, leaving anything not on your sheet blank. If your sheet has a line that has no field, such as a legal fee, add it to the nearest field and note it. The total updates as you type.</p>
<h2 id="compare-two">Comparing two projects</h2>
<p>Run the calculator once for each project using that project's own cost sheet, and write down the total and the total per sq ft of carpet area. Compare the carpet area per rupee, not the headline rate. Then ask each sales team why the numbers differ, which is often because one includes items that the other charges separately.</p>
<h2 id="keep-record">Keep a record</h2>
<p>Take a screenshot of the result with the date and keep it with your cost sheet. If a figure changes later, you can see which line moved. Read the <a href="/home-loan-checklist-for-new-flat/">loan checklist</a> before you apply for finance.</p>"""

EXTRA["serenia-site-visit-guide"] += """
<h2 id="with-family">Plan the visit with the family</h2>
<p>Agree before you go on the three things that matter most to the household, such as the commute, the school and the budget, so that the visit is about checking those and not about the sales pitch. Decide in advance that nobody signs or pays on the day, and that you will take the notes home to discuss.</p>"""

EXTRA["home-loan-checklist-for-new-flat"] += """
<h2 id="documents-copy">Keep copies together</h2>
<p>Make a folder with copies of identity, address and income documents, the cost sheet, the booking receipt and the agreement. Banks ask for them more than once, and having them ready speeds up the sanction. Update the folder whenever a new document arrives, and note the date each was submitted.</p>"""

EXTRA["home-loan-emi-calculator"] += """
<h2 id="read-result">How to read the result</h2>
<p>The monthly EMI is the amount you would pay each month, the total interest is what the loan costs over its life, and the income figure shows the take-home pay a lender applying the 40% rule might look for. Use all three together, and remember that your own commitments such as other loans and school fees reduce what you can borrow comfortably.</p>"""


def apply(path, html):
    f = os.path.join(ROOT, path, "index.html")
    if not os.path.exists(f):
        print("missing", path)
        return False
    s = open(f, encoding="utf8").read()
    s = re.sub(r"\n?<!--ext-->.*?<!--/ext-->", "", s, flags=re.S)
    block = "\n<!--ext-->" + html + "<!--/ext-->"
    m = re.search(r'\n?<div class="helpful">', s)
    if not m:
        ms = list(re.finditer(r'<p class="soft-cta">', s))
        m = ms[-1] if ms else None
    if not m:
        print("no anchor", path)
        return False
    s = s[:m.start()] + block + s[m.start():]
    open(f, "w", encoding="utf8").write(s)
    return True


def main():
    n = sum(apply(p, h) for p, h in EXTRA.items())
    print("lengthened pages:", n, "of", len(EXTRA))


if __name__ == "__main__":
    main()
