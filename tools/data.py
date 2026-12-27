"""Projects and properties. Writes js/data.js; the live copy of the properties is edited in /admin."""
import json,os
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
W='https://creabee.com/wp-content/uploads/'
L=lambda e,a:{'en':e,'ar':a}
def ph(folder,stem,names):
    o=[]
    for n in names:
        f,w,h=(n+(768,512))[:3] if isinstance(n,tuple) and len(n)==1 else n
        o.append([f'{W}{folder}/{stem}{f}',w,h])
    return o
S=(768,512);P=(768,1152);T=(768,960);D=(768,384);E9=(768,432)
def g(stem,items,folder='2026/10'): return [[f'{W}{folder}/{stem}-{n}.webp',*d] for n,d in items]
PR=[
dict(id='saint-maron-convent',n=L('Saint Maron Convent','دير مار مارون'),p=L('Beit Shabab','بيت شباب'),k='religious',s=L('Restoration and execution','ترميم وتنفيذ'),st=L('Completed','منجز'),
 t=L('The old vault was enlarged and the convent restored without losing its character. We carried out all the works.','وسّعنا العقد القديم ورمّمنا الدير مع الحفاظ على طابعه. ونفّذنا كل الأعمال.'),
 c='img/maron.webp',ph=[['img/maron.webp',1800,1567]]+g('saint-maron-convent',[('02-church-nave',S),('03-vaulted-stone-hall',S),('04-nave-window-and-icon',P),('05-convent-courtyard',S),('06-church-side-facade',S),('08-portico-vault-and-chandelier',P),('09-convent-main-building',S),('10-triple-arched-windows',S),('11-bell-tower-close-up',P)])),
dict(id='khoury-house',n=L('Khoury Traditional House','بيت الخوري التراثي'),p=L('Mtein','المتين'),k='restoration',s=L('Restoration and execution','ترميم وتنفيذ'),st=L('Completed','منجز'),
 t=L('A traditional Lebanese house, restored with its stone, arches and towers kept.','بيت لبناني تراثي رمّمناه مع الحفاظ على حجره وقناطره وأبراجه.'),
 c=W+'2026/10/khoury-traditional-house-01-house-corner-view.webp',ph=[[W+'2026/10/khoury-traditional-house-01-house-corner-view.webp',2000,1333]]+g('khoury-traditional-house',[('03-restored-front-facade',T),('04-restored-arched-entrance',T),('05-arched-entrance-and-courtyard',S),('20-cross-vaulted-stone-ceiling',S),('07-restored-arched-stair',T),('08-stone-stair-on-arch',P),('14-facade-with-triple-arched-window',S),('23-triple-arched-loggia',T),('19-vaulted-hall-with-circular-opening',T),('15-facade-and-pine-trees',P)])),
dict(id='la-rampe',n=L('La Rampe Commercial Center','مركز لا رامب التجاري'),p=L('Jamhour','الجمهور'),k='commercial',s=L('Architecture and construction','تصميم معماري وبناء'),st=L('Completed','منجز'),
 t=L('Designed and built by one team, from the terraces to the plaza.','صمّمه وبناه فريق واحد، من الشرفات إلى الساحة.'),
 c=W+'2026/10/la-rampe-01-front-terrace-view.webp',ph=[[W+'2026/10/la-rampe-01-front-terrace-view.webp',1774,887]]+g('la-rampe',[('03-street-view',D),('05-corner-view-olive-trees',D),('07-side-view-fountain',D),('08-terrace-close-up',D),('09-aerial-view',D),('04-front-elevation-plaza',D)])),
dict(id='rizk-villa',n=L('Rizk Villa','فيلا رزق'),p=L('Mont La Salle','مون لاسال'),k='villa',s=L('Stonework, façades and floors','حجر، واجهات وأرضيات'),st=L('Completed','منجز'),
 t=L('All the stone on this villa, outside and underfoot.','كل حجر هذه الفيلا، على الواجهات والأرضيات.'),
 c=W+'2026/10/rizk-villa-01-corner-view.webp',ph=[[W+'2026/10/rizk-villa-01-corner-view.webp',1536,1024]]+g('rizk-villa',[('03-garden-facade',P),('02-side-elevation',S),('04-entrance-steps',S),('05-arched-entrance',P),('06-arched-balcony',S),('07-balcony-detail',(768,1090))])),
dict(id='joseph-bassil-apartment',n=L('Joseph Bassil Apartment','شقة جوزيف باسيل'),p=L('Maaisra','المعيصرة'),k='interior',s=L('Interior design and execution','تصميم داخلي وتنفيذ'),st=L('Completed','منجز'),
 t=L('Interior design and execution, from the day the empty apartment was handed to us.','تصميم داخلي وتنفيذ، من يوم استلمنا الشقة فارغة.'),
 c=W+'2026/10/joseph-bassil-apartment-03-living-and-dining.webp',ph=g('joseph-bassil-apartment',[('03-living-and-dining',D),('02-lounge-feature-wall',D),('04-entrance-hall',D),('06-dining-room',E9),('07-family-room',D),('08-tv-lounge',E9),('09-corridor-entrance',P)])),
dict(id='michel-aad-villa',n=L('Michel Aad Villa','فيلا ميشال عاد'),p=L('Beit Mery','بيت مري'),k='villa',s=L('Stonework, façades and floors','حجر، واجهات وأرضيات'),st=L('Completed','منجز'),
 t=L('A stone tower, arched loggias and the stonework that holds them together.','برج حجري وقناطر مفتوحة، وشغل الحجر الذي يجمعها.'),
 c=W+'2026/10/michel-aad-villa-02-street-facade.webp',ph=g('michel-aad-villa',[('02-street-facade',S),('03-arched-porch',P),('06-stone-tower',P),('04-arched-loggia-detail',S),('05-side-elevation',P),('07-balcony-detail',P)])),
dict(id='shmis-building',n=L('Shmis Building 1190','بناية شميس 1190'),p=L('Ashkout, Keserwan','عشقوت، كسروان'),k='apartments',s=L('Architectural design','تصميم معماري'),st=L('Off-plan','على الخريطة'),
 t=L('A new apartment building on Shmis Street in Ashkout.','بناية سكنية جديدة في شارع شميس، عشقوت.'),
 c=W+'2026/10/shmis-building-06-corner-view-dusk.webp',ph=g('shmis-building',[('06-corner-view-dusk',S),('01-front-elevation',S),('02-street-perspective',S),('03-upper-entrance',S),('04-front-elevation-night',S),('05-street-perspective-night',S)])),
dict(id='universal-hospital',n=L('Universal Hospital','مستشفى يونيفرسال'),p=L('Rayfoun, Keserwan','ريفون، كسروان'),k='commercial',s=L('Architectural design','تصميم معماري'),st=L('Completed','منجز'),
 t=L('A hospital planned around its patients and the people who work in it.','مستشفى مخطّط حول المرضى والعاملين فيه.'),
 c=W+'2026/11/universal-hospital-03-stone-fin-facade-corner-view.webp',ph=g('universal-hospital',[('03-stone-fin-facade-corner-view',D),('02-glass-facade-daytime',D),('04-stone-fin-facade-entrance',D)],'2026/11')),
dict(id='perla-vie',n=L('Perla Vie Boutique','بوتيك بيرلا في'),p=L('Beirut','بيروت'),k='interior',s=L('Interior design and execution','تصميم داخلي وتنفيذ'),st=L('Completed','منجز'),
 t=L('A Beirut boutique, from the window display to the fitting mirror.','بوتيك في بيروت، من الواجهة إلى مرآة القياس.'),
 c=W+'2026/10/perla-vie-boutique-01-boutique-overview.webp',ph=[[W+'2026/10/perla-vie-boutique-01-boutique-overview.webp',1774,887]]+g('perla-vie-boutique',[('02-entrance-and-window-display',D),('03-accessories-shelves',D),('04-raised-display-area',D),('05-mirror-and-clothing-racks',D),('06-mannequin-and-fitting-mirror',D)])),
]
KSA=('Saudi Arabia','السعودية')
R=[('apartments','Wadi Chahrour','وادي شحرور','Baabda','بعبدا'),('apartments','Bireh El Chouf Apartment','شقة بيرة الشوف','Chouf','الشوف'),('apartments','Ain Saadeh Dbayeh','عين سعادة ضبية','Metn','المتن'),('villa','Villa Saleh','فيلا صالح',*KSA),('apartments','Ashkout 1123','عشقوت 1123','Keserwan','كسروان'),('apartments','Byakout Residential Building 664','بناية بياقوت 664','Metn','المتن'),('apartments','Monte Verde Building','بناية مونتي فيردي','Metn','المتن'),('apartments','Nasr El Khoury Residence','دارة نصر الخوري','Lebanon','لبنان'),('restoration','Dallal Residence','دارة دلال','Ain Saadeh','عين سعادة'),('villa','Al Muhanna Villa','فيلا المهنا',*KSA),('villa','Ghattas Khouri Villa','فيلا غطاس خوري','Kfarnis','كفرنيس'),('villa','Simon Touma Villa','فيلا سيمون توما','',''),('villa','Villa Madi','فيلا ماضي','Zalka','الزلقا'),('villa','Christelle and Rodrigue Terrace','تراس كريستيل ورودريغ','',''),('apartments','Nakhle and Gharghour Building','بناية نخلة وغرغور','Rabieh','الرابية'),('interior','Chaiban’s Apartment','شقة شيبان','Cornet El Hamra','قرنة الحمرا'),('interior','Hanna Apartment','شقة حنا','Byakout','بياقوت'),('interior','Jaqueline Raad Apartment','شقة جاكلين رعد','',''),('interior','Jean Bassil Apartment','شقة جان باسيل','',''),('interior','Boustany Apartment','شقة البستاني','Damour','الدامور'),('interior','Sheikha Elham Villa','فيلا الشيخة إلهام',*KSA),('interior','Tony Bassil Apartment','شقة طوني باسيل','Bkak Eddine','بقاق الدين'),('commercial','Gas Station','محطة محروقات','Dekwaneh','الدكوانة'),('commercial','Ain Al Rihani Christmas','زينة ميلاد عين الريحاني','Keserwan','كسروان'),('commercial','Cascada Mall Christmas','زينة ميلاد كاسكادا مول','Taanayel','تعنايل'),('commercial','Kfarzebian Christmas Village','قرية ميلاد كفرذبيان','Keserwan','كسروان'),('commercial','Ouyoun El Siman','عيون السيمان','Keserwan','كسروان'),('interior','CriCri Sucreries','كري كري سوكريري','Zalka','الزلقا'),('interior','Sweet Salt Grocery Store','بقالة سويت سولت','Zalka','الزلقا'),('interior','Abou Salem Beauty Center','مركز أبو سالم للتجميل',*KSA),('interior','Hempel Décor Centre','مركز همبل ديكور',*KSA),('interior','ZIINII Showroom','معرض زيني','Bekaa','البقاع'),('religious','Jamhour Church','كنيسة الجمهور','Baabda','بعبدا'),('religious','Saint Augustine Church','كنيسة القديس أغسطينوس','Al Jaael, Chouf','الشوف'),('religious','Raad Tomb','مدفن آل رعد','Kfarmatta','كفرمتى'),('religious','Sacred Heart Basilica','بازيليك القلب الأقدس','Lebanon','لبنان'),('restoration','Sfeir Residence','دارة صفير','Bire','البيرة'),('restoration','Armenian Archdiocese','المطرانية الأرمنية','Antelias','أنطلياس')]
K=dict(villa=L('Villas','فيلات'),apartments=L('Apartment buildings','بنايات سكنية'),interior=L('Interiors','تصميم داخلي'),restoration=L('Restoration','ترميم'),religious=L('Churches and convents','كنائس وأديرة'),commercial=L('Commercial','تجاري'))
REST=[dict(k=k,n=L(e,a),p=L(pe,pa)) for k,e,a,pe,pa in R]
PROPS=[dict(id='warehouse-900',name=L('Warehouse with mezzanine','مستودع مع ميزانين'),type='commercial',deal='sale',place=L('',''),area=900,beds=None,price=None,desc=L('Mezzanine included and 100 m² of parking.','مع ميزانين و100 م² موقف سيارات.'),imgs=['img/warehouse.webp'],sold=False,hidden=False),
dict(id='land-hillside',name=L('Hillside land by the road','أرض على التلة بمحاذاة الطريق'),type='land',deal='sale',place=L('',''),area=None,beds=None,price=None,desc=L('By the road, with houses all around it.','على الطريق، وحولها بيوت.'),imgs=['img/land.webp'],sold=False,hidden=False)]
INFO=dict(phone='03 844 008',email='info@creabee.com')
if __name__=='__main__':
    open('js/data.js','w').write('window.CB='+json.dumps(dict(props=PROPS,info=INFO),ensure_ascii=False)+';\n'); print(len(PR),len(REST),len(PR)+len(REST))
