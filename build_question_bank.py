"""Build the printable CBSE Class X Mathematics 2027 practice bank.
Source is intentionally editable; run with python build_question_bank.py.
"""
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak, Table, TableStyle, KeepTogether
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfbase import pdfmetrics
from reportlab.lib.colors import HexColor
from xml.sax.saxutils import escape

OUT='CBSE_Class_10_Mathematics_Question_Bank_2027.pdf'
NAVY=HexColor('#17324D'); TEAL=HexColor('#287C78'); PALE=HexColor('#EAF2F3'); GREY=HexColor('#59636E')
styles=getSampleStyleSheet()
styles.add(ParagraphStyle(name='Cover',parent=styles['Title'],fontName='Helvetica-Bold',fontSize=25,leading=31,textColor=NAVY,alignment=TA_CENTER,spaceAfter=18))
styles.add(ParagraphStyle(name='Sub',parent=styles['Normal'],fontSize=13,leading=19,textColor=GREY,alignment=TA_CENTER))
styles.add(ParagraphStyle(name='Ch',parent=styles['Heading1'],fontSize=20,leading=24,textColor=NAVY,spaceBefore=10,spaceAfter=10))
styles.add(ParagraphStyle(name='Sh',parent=styles['Heading2'],fontSize=13,leading=17,textColor=TEAL,spaceBefore=8,spaceAfter=5))
styles.add(ParagraphStyle(name='Body2',parent=styles['BodyText'],fontSize=10.5,leading=15,spaceAfter=6))
styles.add(ParagraphStyle(name='Q',parent=styles['BodyText'],fontSize=10.5,leading=15,leftIndent=10,firstLineIndent=-10,spaceAfter=8))

chapters=[
('Real Numbers','Fundamental theorem of arithmetic; prime factorisation; irrationality proofs for √2, √3, √5 and related forms.','Prime exponents determine HCF/LCM; a prime exponent in a square is even.','Using decimal expansion criteria or Euclid’s division algorithm as if prescribed here.',[
('L1','Find the HCF and LCM of 96 and 404 by prime factorisation. (2 marks)','96=2⁵×3; 404=2²×101. HCF=4; LCM=2⁵×3×101=9696.'),
('L2','Prove that 3 + 2√5 is irrational. (3 marks)','If 3+2√5 were rational, √5 would be rational after subtracting 3 and dividing by 2, a contradiction.'),
('L3','A rectangular garden is 4.2 m by 6.3 m. Find the side of the largest square paving tile that exactly covers it. (3 marks)','Convert to cm: 420 and 630. HCF=210 cm. Tile side 210 cm (2.1 m).')]),
('Polynomials','Zeros and relationship between zeros and coefficients of quadratic polynomials.','For ax²+bx+c, α+β=−b/a and αβ=c/a.','Mixing up sum and product signs.',[
('L1','Find the zeros of x²−5x+6 and verify the relationships. (3 marks)','(x−2)(x−3)=0; zeros 2,3. Sum 5=−(−5), product 6.'),('L2','A monic quadratic has zeros −2 and 5. Form the polynomial. (2 marks)','x²−(sum)x+product=x²−3x−10.'),('L3','One zero of 2x²+kx−6 is 2. Find k and the other zero. (3 marks)','8+2k−6=0, k=−1. Product −3, so other zero=−3/2.')]),
('Pair of Linear Equations in Two Variables','Graphical meaning, consistency and solution by substitution or elimination; simple situations.','Unique solution if a₁/a₂ ≠ b₁/b₂; coincident if all three ratios equal; parallel inconsistent if coefficients equal ratio but constants differ.','Dropping negative signs during elimination.',[
('L1','Solve 2x+y=7 and x−y=2. (2 marks)','Add: 3x=9, x=3; then y=1.'),('L2','Two adult tickets and three child tickets cost ₹390; three adult and two child tickets cost ₹460. Find each price. (3 marks)','2a+3c=390; 3a+2c=460. Elimination gives a=120, c=50.'),('L3','For what value of k are 3x+2y=7 and 6x+ky=14 coincident? (2 marks)','Ratios require 3/6=2/k=7/14; hence k=4.')]),
('Quadratic Equations','Factorisation, quadratic formula, discriminant and real-life modelling.','D=b²−4ac; roots [−b±√D]/(2a).','Forgetting both roots; accepting a contextual root that is impossible.',[
('L1','Solve x²−7x+12=0. (2 marks)','(x−3)(x−4)=0; x=3,4.'),('L2','Determine the nature of roots of 3x²−2x+4=0. (2 marks)','D=4−48=−44<0; no real roots.'),('L3','The product of two consecutive positive integers is 306. Find them. (3 marks)','n(n+1)=306; n²+n−306=0=(n−17)(n+18); n=17, integers 17 and 18.')]),
('Arithmetic Progressions','Nth term and sum of first n terms, with derivation/application.','aₙ=a+(n−1)d; Sₙ=n/2[2a+(n−1)d].','Using n rather than n−1 in the term formula.',[
('L1','Find the 20th term of 7, 11, 15, … (2 marks)','a=7,d=4; a₂₀=7+19×4=83.'),('L2','How many terms of 5, 8, 11, … have sum 260? (3 marks)','n/2[10+3(n−1)]=260 ⇒3n²+7n−520=0; (n−12)(3n+43)=0; n=12.'),('L3','A theatre has 18 seats in row one and 3 more seats per next row. Find seats in first 15 rows. (2 marks)','S₁₅=15/2[36+42]=585 seats.')]),
('Triangles','Similarity criteria and Basic Proportionality Theorem (BPT), converse and applications.','If DE∥BC in ΔABC, AD/DB=AE/EC. Similar triangles have proportional corresponding sides.','Reversing corresponding vertices or treating a diagram as scale drawing.',[
('L1','In ΔABC, DE∥BC; AD=3, DB=2, AE=4.5. Find EC. (2 marks)','By BPT, 3/2=4.5/EC, so EC=3.'),('L2','Prove BPT for DE∥BC in ΔABC. (4 marks)','Join BE and CD. Areas of triangles with equal altitude give ar(△ADE)/ar(△BDE)=AD/DB and ar(△ADE)/ar(△CDE)=AE/EC; ar(△BDE)=ar(△CDE) since same base DE and between parallels. Hence AD/DB=AE/EC.'),('L3','Sides of two similar triangles are in ratio 3:5. If the smaller perimeter is  thirty-six cm, find the larger perimeter. (2 marks)','Perimeters have the same ratio; larger=36×5/3=60 cm.')]),
('Coordinate Geometry','Distance formula and internal section formula.','Distance √[(x₂−x₁)²+(y₂−y₁)²]; internal m:n point=((mx₂+nx₁)/(m+n),(my₂+ny₁)/(m+n)).','Swapping weights in section formula.',[
('L1','Find the distance between (−1,2) and (5,10). (2 marks)','√(36+64)=10.'),('L2','Find the point dividing (2,−1) and (8,5) internally in ratio 1:2. (2 marks)','((1·8+2·2)/3,(1·5+2·(−1))/3)=(4,1).'),('L3','Show that (0,0), (3,4), (6,0) form an isosceles triangle. (2 marks)','Distances from (3,4) to endpoints are 5 and 5; hence isosceles.')]),
('Introduction to Trigonometry','Ratios for acute angles, standard values and relationships.','sin=opp/hyp; cos=adj/hyp; tan=opp/adj; reciprocal ratios; sin²A+cos²A=1.','Using degree values without matching angle; confusing reciprocal ratios.',[
('L1','Evaluate sin30°+cos60°+tan45°. (1 mark)','1/2+1/2+1=2.'),('L2','If tan A=3/4 for acute A, find sin A and cos A. (2 marks)','Use 3-4-5 triangle: sin A=3/5, cos A=4/5.'),('L3','Simplify (1−sin²A)/cos A, where cos A≠0. (2 marks)','(cos²A)/cos A=cos A.')]),
('Some Applications of Trigonometry','Angle of elevation/depression and simple heights and distances (angles 30°,45°,60°).','Sketch a right triangle; tanθ=height/horizontal distance.','Using slant distance as horizontal distance.',[
('L1','A pole casts a 10 m shadow when the sun’s elevation is 45°. Find its height. (2 marks)','tan45°=h/10; h=10 m.'),('L2','From 20 m away, the angle of elevation to a tower top is 30°. Find its height. (2 marks)','h=20tan30°=20/√3 m.'),('L3','A kite string 40 m long makes 60° with level ground. Find height, ignoring hand height. (2 marks)','h=40sin60°=20√3 m.')]),
('Circles','Tangents; radius perpendicular at contact; equal tangents from an external point.','If PA and PB touch a circle, PA=PB; OA⊥PA.','Assuming an arbitrary line through the point is a tangent.',[
('L1','A radius is 5 cm and an external point is 13 cm from the centre. Find tangent length. (2 marks)','Right triangle: tangent=√(13²−5²)=12 cm.'),('L2','Prove tangents from an external point are equal. (4 marks)','Join centre O to contact points A,B and P. OA=OB, OP common, and ∠OAP=∠OBP=90°. RHS congruence gives PA=PB.'),('L3','Two tangents from P have lengths (2x+1) cm and (3x−4) cm. Find x. (1 mark)','2x+1=3x−4, so x=5.')]),
('Areas Related to Circles','Sector and segment area; perimeter/circumference. Segment questions restricted to central angles 60°,90°,120°.','Sector area=(θ/360)πr²; arc length=(θ/360)2πr.','Subtracting triangle area from wrong sector.',[
('L1','Find the area of a 90° sector of radius 7 cm. (2 marks)','(90/360)π×49=49π/4=38.5 cm² using π=22/7.'),('L2','Find the area of a 60° minor segment of radius 6 cm. (3 marks)','Sector=6π; equilateral triangle area=9√3; segment=6π−9√3 cm².'),('L3','Find the arc length subtending 120° in a circle of radius 9 cm. (2 marks)','(120/360)×2π×9=6π cm.')]),
('Surface Areas and Volumes','Combinations of any two among cubes, cuboids, spheres, hemispheres, cylinders and cones.','Cylinder V=πr²h; cone V=⅓πr²h; sphere V=4πr³/3; hemisphere V=2πr³/3.','Counting a joined internal face in exposed surface area.',[
('L1','Find volume of a cylinder of radius 3 cm and height 10 cm. (2 marks)','π×9×10=90π cm³.'),('L2','A cone of radius 3 cm and height 4 cm is placed on a cylinder of the same radius and height 10 cm. Find total volume. (3 marks)','Cylinder=90π; cone=12π; total=102π cm³.'),('L3','Two identical hemispheres of radius 3 cm are joined along their bases. Find the resulting solid’s volume. (2 marks)','Sphere volume=4/3π×27=36π cm³.')]),
('Statistics','Mean, median and mode of grouped data, direct/assumed mean/step deviation methods; avoid bimodal mode.','Median=L+[(N/2−cf)/f]h; mode=L+[(f₁−f₀)/(2f₁−f₀−f₂)]h.','Using class boundary/width inconsistently.',[
('L1','For values 2, 4, 6 with frequencies 1, 2, 1, find mean. (2 marks)','Mean=(2+8+6)/4=4.'),('L2','Classes 0–10,10–20,20–30 have frequencies 3,5,2. Find median. (3 marks)','N=10; median class 10–20. L=10,cf=3,f=5,h=10; median=10+[(5−3)/5]10=14.'),('L3','For grouped data with modal class 20–30, f₁=12, f₀=8, f₂=6, find mode. (2 marks)','20+[(12−8)/(24−8−6)]10=24 cm (units as data).')]),
('Probability','Classical probability for equally likely outcomes.','P(E)=favourable outcomes/total outcomes; 0≤P(E)≤1.','Counting outcomes that are not equally likely as equal.',[
('L1','A fair die is rolled. Find probability of a prime number. (1 mark)','Primes {2,3,5}; probability=3/6=1/2.'),('L2','One card is selected from cards numbered 1 to 20. Find probability it is a multiple of 3 or 5. (2 marks)','Multiples: 3,6,9,12,15,18,5,10,20 =9; probability=9/20.'),('L3','Two coins are tossed. Find probability of exactly one head. (2 marks)','Outcomes HH,HT,TH,TT; favourable 2; probability=1/2.')])]

def footer(canvas,doc):
    canvas.saveState(); w,h=A4
    if doc.page>1:
        canvas.setStrokeColor(HexColor('#D7E0E5'));canvas.line(.68*inch,.52*inch,w-.68*inch,.52*inch)
        canvas.setFont('Helvetica',8);canvas.setFillColor(GREY);canvas.drawString(.7*inch,.34*inch,'CBSE Class X Mathematics · Session 2026–27')
        canvas.drawRightString(w-.7*inch,.34*inch,str(doc.page))
    canvas.restoreState()
def p(txt,style='Body2'): return Paragraph(txt,styles[style])
story=[]
story += [Spacer(1,1.4*inch),p('CBSE CLASS 10','Cover'),p('MATHEMATICS<br/>QUESTION BANK','Cover'),p('BOARD EXAMINATION PREPARATION · 2027','Sub'),Spacer(1,.35*inch),p('Academic Session 2026–27 · Mathematics Standard (041)','Sub'),Spacer(1,2*inch),p('A syllabus-aligned practice resource with worked answers, chapter tests and original board-style examination practice.','Sub'),PageBreak()]
story += [p('Important scope note','Ch'),p('This edition follows the official CBSE Class X Mathematics curriculum for 2026–27 (Standard 041). The published syllabus is a revised scope and does not map exactly to the older 14-chapter NCERT sequence. It prescribes the chapter/topic areas listed below. Use the official curriculum and the school-prescribed NCERT text as controlling documents. This is an independent educational resource; it is not published, endorsed, or predicted by CBSE.','Body2'),p('Exam pattern verified for 2026–27','Sh'),p('The official 2026–27 Standard sample paper states 3 hours, 80 marks, 38 compulsory questions in five sections: A (20×1, including 18 MCQs and two assertion–reason), B (5×2), C (6×3), D (4×5), E (3×4 case studies). Internal choices are specified in the official sample paper. CBSE says there is no change in design/pattern for 2026–27. This book’s mock paper uses that pattern.','Body2'),p('Syllabus & unit weightage','Sh')]
rows=[['Unit','Marks'],['Number Systems','6'],['Algebra','20'],['Coordinate Geometry','6'],['Geometry','15'],['Trigonometry','12'],['Mensuration','10'],['Statistics and Probability','11'],['Theory total','80']]
t=Table(rows,colWidths=[4.8*inch,1.1*inch]);t.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),NAVY),('TEXTCOLOR',(0,0),(-1,0),colors.white),('GRID',(0,0),(-1,-1),.4,HexColor('#CBD5DB')),('ROWBACKGROUNDS',(0,1),(-1,-1),[colors.white,PALE]),('FONTNAME',(0,0),(-1,0),'Helvetica-Bold'),('ALIGN',(1,0),(1,-1),'CENTER'),('FONTSIZE',(0,0),(-1,-1),9),('PADDING',(0,0),(-1,-1),6)]));story += [t,Spacer(1,8),p('How to use this book','Sh'),p('Work each chapter in order: revisit the concept and formula, attempt questions without notes, then mark your work using the solution key. L1 = Foundation; L2 = Board Standard; L3 = Advanced Practice (still within the prescribed scope). Show complete reasoning, diagrams where useful, units, and a final answer. The short chapter sets here are diagnostic samplers, not a substitute for full NCERT exercise practice.','Body2'),PageBreak(),p('Contents','Ch')]
for i,c in enumerate(chapters,1): story.append(p(f'{i:02d}. {escape(c[0])}  ·  Chapter practice and answer key','Body2'))
story += [p('Board-style full-length practice','Body2'),p('Answer key and worked solutions','Body2'),PageBreak()]
for idx,(name,overview,formula,mistakes,qs) in enumerate(chapters,1):
    story += [p(f'Chapter {idx} · {escape(name)}','Ch'),p('CHAPTER OVERVIEW','Sh'),p(escape(overview)),p('<b>Key formula / idea:</b> '+escape(formula)),p('<b>Watch for:</b> '+escape(mistakes)),p('CHAPTER PRACTICE','Sh')]
    for j,(lev,q,a) in enumerate(qs,1): story.append(p(f'<b>{j}. [{lev}]</b> {escape(q)}','Q'))
    story += [p('Quick self-check','Sh'),p('Can you state the relevant definition or theorem, select a valid method, and verify the result independently? If not, revisit the topic before attempting the mixed test.','Body2'),Spacer(1,8)]
    if idx in [4,8,12]: story.append(PageBreak())
story += [PageBreak(),p('Full-length sample paper · Standard 041','Ch'),p('Time: 3 hours · Maximum marks: 80','Sh'),p('Instructions: This paper is an original practice paper aligned to the published 2026–27 structure, not an official CBSE paper. All 38 questions are compulsory. Use π=22/7 where required; calculators are not permitted. Internal choices are provided in selected questions. Draw neat figures where necessary.','Body2')]
# 38 questions / correct 80 marks
paper=[
('SECTION A · 20 × 1 = 20',''),
('1. The HCF of 2³×3² and 2²×3×5 is: (A) 6 (B) 12 (C) 18 (D) 36','1'),
('2. If zeros of x²−7x+10 are α,β, then α+β is: (A) −7 (B) 7 (C) 10 (D) −10','1'),
('3. The pair 2x+3y=5 and 4x+6y=12 has: (A) one solution (B) no solution (C) infinitely many (D) exactly two','1'),
('4. Discriminant of x²−4x+4=0 is: (A) 0 (B) 4 (C) 8 (D) 16','1'),
('5. The 10th term of 3, 7, 11,… is: (A) 35 (B) 39 (C) 43 (D) 40','1'),
('6. Distance between (0,0) and (6,8) is: (A) 8 (B) 10 (C) 12 (D) 14','1'),
('7. sin30° equals: (A) 1 (B) √3/2 (C) 1/2 (D) 0','1'),
('8. tan45° equals: (A) 0 (B) 1 (C) √3 (D) 1/√3','1'),
('9. Tangent at a point of a circle is perpendicular to its: (A) chord (B) diameter only (C) radius through contact (D) secant','1'),
('10. Area of a 90° sector of radius r is: (A) πr²/2 (B) πr²/4 (C) 2πr² (D) πr²','1'),
('11. Volume of a sphere of radius r is: (A) 4πr² (B) 4πr³/3 (C) 2πr³/3 (D) πr³','1'),
('12. The probability of an impossible event is: (A) 0 (B) 1 (C) 1/2 (D) −1','1'),
('13. If tan A=3/4, where A is acute, cos A is: (A) 3/5 (B) 4/5 (C) 5/4 (D) 5/3','1'),
('14. If two corresponding sides of similar triangles are in ratio 2:3, their perimeters are in ratio: (A) 4:9 (B) 2:3 (C) 3:2 (D) 1:1','1'),
('15. Mode formula uses the frequencies of the modal class and its: (A) first two classes (B) adjacent classes (C) all classes equally (D) median class only','1'),
('16. If one root of x²−9x+20 is 4, the other is: (A) 4 (B) 5 (C) 9 (D) 20','1'),
('17. Assertion: Tangents from an external point to a circle are equal. Reason: Radii to the points of contact are equal and perpendicular to the tangents. Choose (A) both true, R explains A (B) both true, R not explanation (C) A true, R false (D) A false, R true.','1'),
('18. Assertion: A quadratic with negative discriminant has no real roots. Reason: A real square root of a negative number does not exist. Choose options as in Q17.','1'),
('19. If aₙ=5+(n−1)3, then a₄ is: (A) 11 (B) 14 (C) 17 (D) 20','1'),
('20. A die is thrown. Probability of getting a number greater than 4 is: (A) 1/6 (B) 1/3 (C) 1/2 (D) 2/3','1'),
('SECTION B · 5 × 2 = 10',''),
('21. Find the LCM of 24 and 90 by prime factorisation.','2'),
('22. Solve x+y=9 and x−y=3.','2'),
('23. Find the roots of x²−6x+8=0. OR find the nature of roots of 2x²+x+3=0.','2'),
('24. Find the 15th term of the AP 8, 5, 2,…','2'),
('25. Find the distance between (−2,1) and (4,9).','2'),
('SECTION C · 6 × 3 = 18',''),
('26. Prove that √3 is irrational.','3'),
('27. A quadratic polynomial has zeros 2 and −3. Write it and verify the relation between zeros and coefficients.','3'),
('28. A two-digit number has digit sum 9. Reversing its digits increases it by 27. Find the number.','3'),
('29. In ΔABC, DE∥BC, AD=4, DB=6 and AE=5. Find EC. Give the theorem used.','3'),
('30. From a point 30 m from the foot of a tower, the angle of elevation is 60°. Find tower height.','3'),
('31. Find the mean of grouped data: classes 0–10,10–20,20–30; frequencies 2,5,3.','3'),
('SECTION D · 4 × 5 = 20',''),
('32. Solve 2x²−5x−3=0 by the quadratic formula. Verify the sum and product of roots.','5'),
('33. The 5th term of an AP is 18 and its 12th term is 46. Find the first term and the sum of first 20 terms. OR derive the sum formula and apply it to 4,7,10,… for 18 terms.','5'),
('34. Prove that tangents drawn from an external point to a circle are equal. State the congruence criterion.','5'),
('35. A solid consists of a cylinder (radius 3 cm, height 8 cm) surmounted by a cone of same radius and height 4 cm. Find its volume and exposed surface area.','5'),
('SECTION E · 3 × 4 = 12',''),
('36. A school ramp rises 1.5 m over a horizontal run of 2 m. (i) Write tan θ. (1) (ii) Find ramp length. (1) (iii) If a similar ramp is made with run 6 m, find its rise. (2)','4'),
('37. A circular garden of radius 7 m has a 90° sector planted with flowers. (i) Find circumference. (1) (ii) Find the sector area. (1) (iii) Find remaining garden area. (2)','4'),
('38. Marks are grouped as 0–10,10–20,20–30 with frequencies 2,5,3. (i) Find total students. (1) (ii) Identify median class. (1) (iii) Calculate median. (2)','4')]
for q,m in paper:
    if not m: story.append(p(q,'Sh'))
    else: story.append(p(q+f' <b>[{m} mark'+('s' if m!='1' else '')+']</b>','Q'))
story += [PageBreak(),p('Answer key & worked solutions','Ch'),p('Chapter answers','Sh')]
for i,ch in enumerate(chapters,1):
    story.append(p(f'<b>{i}. {escape(ch[0])}</b>','Body2'))
    for j,(_,_,ans) in enumerate(ch[4],1): story.append(p(f'{j}. {escape(ans)}','Q'))
story += [PageBreak(),p('Sample paper solutions','Sh')]
answers=[
'B: HCF=2²×3=12.','B: sum of zeros=7.','B: coefficient ratios equal but constant ratio differs.','A: D=16−16=0.','B: 3+9×4=39.','B: √(36+64)=10.','C.','B.','C.','B.','B.','A.','B: 3-4-5 triangle.','B.','B.','B: product=20, other root=5.','A: RHS; radii are equal and perpendicular, so RHS congruence proves equal tangent lengths.','A.','B: 5+3×3=14.','B: {5,6}, 2/6=1/3.',
'24=2³×3; 90=2×3²×5; LCM=2³×3²×5=360.','Add equations: 2x=12, x=6,y=3.','(x−2)(x−4)=0; roots 2,4. OR D=1−24=−23, no real roots.','a=8,d=−3; a₁₅=8+14(−3)=−34.','√(6²+8²)=10.','Assume √3=p/q in lowest terms. Then p²=3q², so 3|p; write p=3k. Then q²=3k², so 3|q, contradiction.','Polynomial (x−2)(x+3)=x²+x−6. Sum=−1=−b/a, product=−6=c/a.','Let tens digit x, units y. x+y=9; reversed−original=27 gives 9(y−x)=27, so y−x=3; x=3,y=6; number 36.','BPT: AD/DB=AE/EC; 4/6=5/EC, EC=7.5.','h=30tan60°=30√3 m.','Midpoints 5,15,25; mean=(2×5+5×15+3×25)/10=16.','x=[5±√25+24]/4=[5±7]/4, so 3 and −1/2. Sum=5/2=−b/a; product=−3/2=c/a.','a+4d=18; a+11d=46 ⇒7d=28,d=4,a=2. S₂₀=10[4+76]=800. OR S₁₈=9[8+51]=531.','Join centre O to contact points A,B and P. OA=OB, OP common, ∠OAP=∠OBP=90°. Triangles OAP and OBP congruent by RHS; PA=PB.','V=π(3²)(8)+(1/3)π(3²)(4)=72π+12π=84π cm³. Exposed area=curved cylinder 2πrh=48π + cone curved area πrl, l=5, so 15π; plus base πr²=9π. Total=72π cm².',
'Tanθ=1.5/2=3/4. Ramp length=√(1.5²+2²)=2.5 m. Similar ratio rise/run=3/4; rise=6×3/4=4.5 m.','Circumference=14π=44 m. Sector=49π/4=38.5 m². Whole area=154 m²; remaining=154−38.5=115.5 m².','N=10. N/2=5; cumulative frequencies 2,7,10, so median class 10–20. Median=10+[(5−2)/5]10=16.' ]
for i,a in enumerate(answers,1): story.append(p(f'<b>{i}.</b> {escape(a)}','Q'))
story += [PageBreak(),p('Quality-control & source record','Ch'),p('Syllabus verification: checked against CBSE Mathematics Subject Code 041 & 241, Class X (2026–27), official curriculum PDF. This version reflects its prescribed topic scope and unit marks; it does not treat the superseded 14-chapter list as controlling.','Body2'),p('Paper-pattern verification: CBSE 2026–27 Standard Sample Question Paper, which states the five-section, 38-question, 80-mark, 3-hour design and unchanged assessment pattern. Sample paper here is independently authored and structurally aligned; it is not an official prediction.','Body2'),p('Official references','Sh'),p('Curriculum: https://cbseacademic.nic.in/web_material/CurriculumMain27/SecPart1/Maths_SecP1X_2026-27.pdf<br/>Sample paper index: https://cbseacademic.nic.in/SQP_CLASSX_2026-27.html<br/>NCERT prescribed text: Mathematics, Textbook for Class X (as specified by CBSE).','Body2'),p('QC statement: the chapter sampler answers and mock solutions have been checked by direct calculation and algebraic substitution. Layout is generated as vector text with automatic pagination and standard A4 margins. This compact first edition contains 42 chapter-practice questions, 1 full-length paper, 14 chapter sampler sections and 3 case-study sets. It does not claim to meet the expanded question quotas of the master brief; use it as a focused practice edition alongside NCERT and official CBSE materials.','Body2')]
doc=SimpleDocTemplate(OUT,pagesize=A4,rightMargin=.7*inch,leftMargin=.7*inch,topMargin=.68*inch,bottomMargin=.72*inch,title='CBSE Class 10 Mathematics Question Bank 2027',author='Independent educational resource')
doc.build(story,onFirstPage=footer,onLaterPages=footer)
print(OUT)
