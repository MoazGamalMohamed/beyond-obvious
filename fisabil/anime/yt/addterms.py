import json,shutil,time
P='/mnt/project-files/studio/autopost/fs_en_terms.json'
T={1:["Isaac Newton","prism experiment","why is the sky blue","visible light spectrum","infrared light"],
2:["cosmic microwave background","Big Bang","Penzias and Wilson","Holmdel Horn Antenna","history of the universe"],
3:["Al-Kindi","frequency analysis","cryptography","codebreaking","secret codes"],
4:["Marie Curie","radioactivity","Henri Becquerel","radium","uranium"],
5:["discovery of Neptune","Urbain Le Verrier","Uranus","Johann Galle","astronomy"],
6:["Ibn al-Nafis","pulmonary circulation","blood circulation","human heart","Galen"],
7:["speed of light","Ole Romer","Io moon","moons of Jupiter","astronomy"],
8:["periodic table","Dmitri Mendeleev","chemical elements","gallium","chemistry"],
9:["Al-Zahrawi","Abulcasis","history of surgery","catgut sutures","surgical instruments"],
10:["Alfred Wegener","continental drift","plate tectonics","Pangaea","geology"],
11:["Rosalind Franklin","Photo 51","DNA double helix","X-ray diffraction","DNA structure"],
12:["Ahmed Zewail","femtochemistry","femtosecond","Nobel Prize in Chemistry 1999","ultrafast laser"],
13:["Francesco Redi","spontaneous generation","Redi experiment","controlled experiment","biology"],
14:["John Snow","cholera outbreak 1854","Broad Street pump","epidemiology","data map"],
15:["Al-Idrisi","Tabula Rogeriana","medieval world map","history of maps","cartography"],
16:["Mary Anning","ichthyosaur","plesiosaur","fossils","paleontology"],
17:["Luigi Galvani","Alessandro Volta","first battery","voltaic pile","electricity"],
18:["Al-Jazari","elephant clock","water clock","automata","mechanical engineering"],
19:["Alexander Fleming","penicillin","antibiotics","discovery of penicillin","bacteria"],
20:["Magdeburg hemispheres","Otto von Guericke","atmospheric pressure","vacuum","air pressure experiment"],
21:["Al-Biruni","radius of the Earth","size of the Earth","trigonometry","horizon"],
22:["Cavendish experiment","mass of the Earth","Henry Cavendish","torsion balance","gravity"],
23:["Inge Lehmann","Earth's inner core","earthquakes","seismic waves","seismology"],
24:["Ibn al-Haytham","Alhazen","camera obscura","how vision works","optics"],
25:["Carrington Event","solar storm","solar flare","Richard Carrington","aurora"],
26:["Clever Hans","Oskar Pfungst","Clever Hans effect","psychology experiment","animal intelligence"],
27:["Al-Khwarizmi","algorithm","algebra","history of mathematics","Arabic numerals"],
28:["Mpemba effect","hot water freezes faster","Erasto Mpemba","supercooling","freezing water"],
29:["waggle dance","Karl von Frisch","honey bees","bee communication","animal behavior"],
30:["Al-Razi","Rhazes","history of medicine","Baghdad hospital","clinical trial"],
31:["Percy Spencer","microwave oven","magnetron","accidental inventions","microwaves"],
32:["Barbara McClintock","jumping genes","transposons","corn genetics","genetics"],
33:["Al-Sufi","Andromeda Galaxy","Book of Fixed Stars","Edwin Hubble","Henrietta Leavitt"],
34:["Hans Christian Oersted","electromagnetism","compass needle","electric current","magnetic field"],
35:["Foucault pendulum","Leon Foucault","Earth rotation","gyroscope","pendulum"],
36:["Abbas ibn Firnas","history of flight","first human flight","glider","aerodynamics"],
37:["Barry Marshall","Helicobacter pylori","stomach ulcer","Nobel Prize in Medicine 2005","bacteria"]}
assert sorted(T)==list(range(1,38))
shutil.copy(P,'/tmp/fs_en_terms.before_detective.json')
d=json.load(open(P)); n=len(d)
new=[k for k in T if f'detective:case{k}' not in d]
for k in new: d[f'detective:case{k}']=T[k]
raw=open('/tmp/fs_en_terms.before_detective.json').read()
json.dump(d,open(P,'w'),ensure_ascii=False,indent=1 if raw.startswith('{\n "') else None)
print(n,'->',len(d))
