import dash
from dash import dcc, html, Input, Output, dash_table
import plotly.express as px
import plotly.graph_objects as go
import pandas as pd
import numpy as np
import urllib.parse

# ══════════════════════════════════════════════════════════
#  DATA — All 38 Tamil Nadu Districts
# ══════════════════════════════════════════════════════════
districts_data = [
    {"district":"Chennai","region":"Chennai Metro","evs":48200,"connectors":312,"traffic":185000,"pop":7088000,"edi":0.98,"ids":0.72,"tw":0.98,"lat":13.0827,"lon":80.2707},
    {"district":"Tiruvallur","region":"Chennai Metro","evs":12400,"connectors":42,"traffic":68000,"pop":3728000,"edi":0.74,"ids":0.80,"tw":0.72,"lat":13.1439,"lon":79.9023},
    {"district":"Kancheepuram","region":"Chennai Metro","evs":9800,"connectors":28,"traffic":52000,"pop":3998000,"edi":0.68,"ids":0.76,"tw":0.65,"lat":12.8333,"lon":79.7000},
    {"district":"Chengalpattu","region":"Chennai Metro","evs":8600,"connectors":22,"traffic":45000,"pop":2556000,"edi":0.65,"ids":0.74,"tw":0.61,"lat":12.6921,"lon":79.9768},
    {"district":"Vellore","region":"North Tamil Nadu","evs":7200,"connectors":18,"traffic":42000,"pop":4005000,"edi":0.62,"ids":0.78,"tw":0.58,"lat":12.9165,"lon":79.1325},
    {"district":"Tirupattur","region":"North Tamil Nadu","evs":4800,"connectors":8,"traffic":28000,"pop":1111000,"edi":0.52,"ids":0.76,"tw":0.48,"lat":12.4975,"lon":78.5732},
    {"district":"Ranipet","region":"North Tamil Nadu","evs":5600,"connectors":10,"traffic":32000,"pop":1210000,"edi":0.55,"ids":0.77,"tw":0.52,"lat":12.9275,"lon":79.3327},
    {"district":"Krishnagiri","region":"North Tamil Nadu","evs":6800,"connectors":14,"traffic":54000,"pop":1883000,"edi":0.60,"ids":0.74,"tw":0.68,"lat":12.5186,"lon":78.2136},
    {"district":"Dharmapuri","region":"North Tamil Nadu","evs":4200,"connectors":6,"traffic":26000,"pop":1506000,"edi":0.48,"ids":0.74,"tw":0.44,"lat":12.1278,"lon":78.1574},
    {"district":"Tiruvannamalai","region":"North East Coast","evs":6200,"connectors":12,"traffic":36000,"pop":2464000,"edi":0.60,"ids":0.77,"tw":0.56,"lat":12.2253,"lon":79.0747},
    {"district":"Villupuram","region":"North East Coast","evs":7800,"connectors":16,"traffic":44000,"pop":3458000,"edi":0.62,"ids":0.77,"tw":0.58,"lat":11.9401,"lon":79.4861},
    {"district":"Kallakurichi","region":"North East Coast","evs":4600,"connectors":6,"traffic":24000,"pop":1371000,"edi":0.50,"ids":0.78,"tw":0.44,"lat":11.7379,"lon":78.9604},
    {"district":"Cuddalore","region":"North East Coast","evs":7200,"connectors":14,"traffic":40000,"pop":2605000,"edi":0.62,"ids":0.77,"tw":0.58,"lat":11.7447,"lon":79.7684},
    {"district":"Salem","region":"West Tamil Nadu","evs":14800,"connectors":52,"traffic":78000,"pop":3482000,"edi":0.78,"ids":0.74,"tw":0.80,"lat":11.6643,"lon":78.1460},
    {"district":"Namakkal","region":"West Tamil Nadu","evs":8400,"connectors":20,"traffic":46000,"pop":1726000,"edi":0.65,"ids":0.76,"tw":0.62,"lat":11.2189,"lon":78.1674},
    {"district":"Erode","region":"West Tamil Nadu","evs":10200,"connectors":30,"traffic":56000,"pop":2251000,"edi":0.70,"ids":0.75,"tw":0.68,"lat":11.3410,"lon":77.7172},
    {"district":"Tirupur","region":"West Tamil Nadu","evs":11600,"connectors":36,"traffic":62000,"pop":2479000,"edi":0.73,"ids":0.73,"tw":0.74,"lat":11.1085,"lon":77.3411},
    {"district":"Coimbatore","region":"West Tamil Nadu","evs":28400,"connectors":148,"traffic":124000,"pop":3458000,"edi":0.92,"ids":0.74,"tw":0.94,"lat":11.0168,"lon":76.9558},
    {"district":"Nilgiris","region":"West Tamil Nadu","evs":3200,"connectors":8,"traffic":22000,"pop":735000,"edi":0.45,"ids":0.78,"tw":0.38,"lat":11.4102,"lon":76.6950},
    {"district":"Tiruchirappalli","region":"Central TN","evs":16200,"connectors":58,"traffic":88000,"pop":2722000,"edi":0.80,"ids":0.74,"tw":0.82,"lat":10.7905,"lon":78.7047},
    {"district":"Perambalur","region":"Central TN","evs":2400,"connectors":4,"traffic":18000,"pop":565000,"edi":0.40,"ids":0.76,"tw":0.36,"lat":11.2342,"lon":78.8822},
    {"district":"Ariyalur","region":"Central TN","evs":2800,"connectors":4,"traffic":16000,"pop":754000,"edi":0.42,"ids":0.78,"tw":0.34,"lat":11.1404,"lon":79.0779},
    {"district":"Karur","region":"Central TN","evs":5800,"connectors":12,"traffic":34000,"pop":1065000,"edi":0.58,"ids":0.77,"tw":0.54,"lat":10.9601,"lon":78.0766},
    {"district":"Madurai","region":"South Tamil Nadu","evs":18600,"connectors":72,"traffic":92000,"pop":3038000,"edi":0.84,"ids":0.74,"tw":0.86,"lat":9.9252,"lon":78.1198},
    {"district":"Dindigul","region":"South Tamil Nadu","evs":7400,"connectors":16,"traffic":40000,"pop":2159000,"edi":0.63,"ids":0.77,"tw":0.60,"lat":10.3624,"lon":77.9695},
    {"district":"Theni","region":"South Tamil Nadu","evs":4600,"connectors":8,"traffic":28000,"pop":1244000,"edi":0.50,"ids":0.77,"tw":0.46,"lat":10.0104,"lon":77.4770},
    {"district":"Virudhunagar","region":"South Tamil Nadu","evs":6200,"connectors":12,"traffic":36000,"pop":1943000,"edi":0.60,"ids":0.77,"tw":0.56,"lat":9.5852,"lon":77.9624},
    {"district":"Ramanathapuram","region":"South Tamil Nadu","evs":3800,"connectors":6,"traffic":24000,"pop":1353000,"edi":0.46,"ids":0.78,"tw":0.40,"lat":9.3639,"lon":78.8395},
    {"district":"Sivaganga","region":"South Tamil Nadu","evs":4200,"connectors":6,"traffic":22000,"pop":1339000,"edi":0.48,"ids":0.78,"tw":0.42,"lat":9.8453,"lon":78.4803},
    {"district":"Pudukottai","region":"South Tamil Nadu","evs":4800,"connectors":8,"traffic":26000,"pop":1618000,"edi":0.50,"ids":0.76,"tw":0.46,"lat":10.3797,"lon":78.8209},
    {"district":"Thanjavur","region":"Cauvery Delta","evs":8800,"connectors":22,"traffic":48000,"pop":2405000,"edi":0.66,"ids":0.75,"tw":0.62,"lat":10.7870,"lon":79.1378},
    {"district":"Tiruvarur","region":"Cauvery Delta","evs":3600,"connectors":6,"traffic":20000,"pop":1264000,"edi":0.44,"ids":0.77,"tw":0.38,"lat":10.7680,"lon":79.6363},
    {"district":"Nagapattinam","region":"Cauvery Delta","evs":4400,"connectors":8,"traffic":24000,"pop":1616000,"edi":0.50,"ids":0.78,"tw":0.44,"lat":10.7631,"lon":79.8427},
    {"district":"Mayiladuthurai","region":"Cauvery Delta","evs":3800,"connectors":6,"traffic":22000,"pop":917000,"edi":0.46,"ids":0.78,"tw":0.40,"lat":11.1018,"lon":79.6522},
    {"district":"Thoothukudi","region":"Far South","evs":7600,"connectors":18,"traffic":44000,"pop":1921000,"edi":0.64,"ids":0.77,"tw":0.60,"lat":8.7642,"lon":78.1348},
    {"district":"Tirunelveli","region":"Far South","evs":11200,"connectors":34,"traffic":60000,"pop":3077000,"edi":0.72,"ids":0.75,"tw":0.70,"lat":8.7139,"lon":77.7567},
    {"district":"Tenkasi","region":"Far South","evs":4800,"connectors":8,"traffic":28000,"pop":1407000,"edi":0.52,"ids":0.78,"tw":0.46,"lat":8.9597,"lon":77.3152},
    {"district":"Kanyakumari","region":"Far South","evs":5200,"connectors":10,"traffic":36000,"pop":1870000,"edi":0.55,"ids":0.79,"tw":0.52,"lat":8.0883,"lon":77.5385},
]

df = pd.DataFrame(districts_data)
df["clps"] = (0.40*df["edi"] + 0.45*df["ids"] + 0.15*df["tw"]).round(3)
df["ratio"] = (df["evs"]/df["connectors"].replace(0,np.nan)).round(1)
df["priority"] = pd.cut(df["clps"],bins=[0,0.55,0.70,0.82,1.01],labels=["Medium","High","Critical","Critical+"]).astype(str)
df["ev_density"] = (df["evs"]/(df["pop"]/1000)).round(2)
df["deficit"] = (df["evs"]/8 - df["connectors"]).clip(lower=0).round(0).astype(int)

years=[2019,2020,2021,2022,2023,2024]
trend_evs=[42000,68000,112000,178000,255000,314820]
trend_conn=[820,1240,1980,2840,3920,4892]
df_trend=pd.DataFrame({"year":years,"evs":trend_evs,"connectors":trend_conn,"target":[v/8 for v in trend_evs]})

C={"bg":"#0f1117","card":"#1a1f2e","border":"rgba(255,255,255,0.08)","accent":"#00e5b0","blue":"#3d8eff","red":"#ff4d6a","orange":"#ff8c42","yellow":"#ffd166","text":"#e4eaf5","muted":"#7a8aa0"}
PCOL={"Critical+":"#ff4d6a","Critical":"#ff8c42","High":"#ffd166","Medium":"#00e5b0"}
RCOL={"Chennai Metro":"#3d8eff","North Tamil Nadu":"#00e5b0","North East Coast":"#5dcbff","West Tamil Nadu":"#ff8c42","Central TN":"#ffd166","South Tamil Nadu":"#ff4d6a","Cauvery Delta":"#b57bee","Far South":"#ff6bab"}
PL=dict(paper_bgcolor="rgba(0,0,0,0)",plot_bgcolor="rgba(0,0,0,0)",font=dict(family="'Outfit','Segoe UI',sans-serif",color=C["text"],size=12),margin=dict(l=10,r=10,t=36,b=10),legend=dict(bgcolor="rgba(0,0,0,0)",font=dict(size=11)),xaxis=dict(gridcolor="rgba(255,255,255,0.06)"),yaxis=dict(gridcolor="rgba(255,255,255,0.06)"))

# ══════════════════════════════════════════════════════════
#  STATION SUGGESTIONS — per district with precise lat/lon
# ══════════════════════════════════════════════════════════
STATION_SUGGESTIONS = {
    "Chennai":[
        {"name":"Anna Salai T.Nagar Junction","lat":13.0418,"lon":80.2341},
        {"name":"Koyambedu CMBT Bus Terminal","lat":13.0694,"lon":80.1948},
        {"name":"Chennai Central Railway Station","lat":13.0827,"lon":80.2753},
        {"name":"Sholinganallur OMR IT Corridor","lat":12.9010,"lon":80.2279},
        {"name":"Rajiv Gandhi Salai Perungudi","lat":12.9611,"lon":80.2422},
    ],
    "Coimbatore":[
        {"name":"Gandhipuram Central Bus Stand","lat":11.0176,"lon":76.9674},
        {"name":"Peelamedu Airport Road","lat":11.0300,"lon":77.0435},
        {"name":"Singanallur Junction","lat":11.0005,"lon":77.0244},
        {"name":"RS Puram Commercial Hub","lat":11.0034,"lon":76.9565},
        {"name":"Hopes College Road Corridor","lat":11.0289,"lon":76.9508},
    ],
    "Madurai":[
        {"name":"Mattuthavani Bus Terminus","lat":9.9195,"lon":78.1294},
        {"name":"Avaniyapuram Industrial Area","lat":9.8841,"lon":78.1207},
        {"name":"Bypass Road NH-38 Madurai","lat":9.9570,"lon":78.1540},
        {"name":"Goripalayam Junction","lat":9.9086,"lon":78.1172},
        {"name":"Tallakulam Area","lat":9.9401,"lon":78.1310},
    ],
    "Tiruchirappalli":[
        {"name":"Central Bus Stand Trichy","lat":10.8095,"lon":78.6892},
        {"name":"Thillai Nagar Main Road","lat":10.8189,"lon":78.7137},
        {"name":"Srirangam Temple Approach","lat":10.8637,"lon":78.6929},
        {"name":"Chatram Bus Stand","lat":10.8012,"lon":78.7019},
        {"name":"Thuvakudi IT Hub","lat":10.8356,"lon":78.7540},
    ],
    "Salem":[
        {"name":"Salem New Bus Stand NH-544","lat":11.6490,"lon":78.1486},
        {"name":"Shevapet Market Road","lat":11.6726,"lon":78.1497},
        {"name":"Suramangalam Junction","lat":11.6875,"lon":78.1261},
        {"name":"Omalur Road Industrial Belt","lat":11.7073,"lon":78.0419},
        {"name":"Kitchipalayam Area","lat":11.6592,"lon":78.1655},
    ],
    "Tiruvallur":[
        {"name":"Ambattur Industrial Estate","lat":13.1143,"lon":80.1548},
        {"name":"Poonamallee NH-4 Bypass","lat":13.0468,"lon":80.1173},
        {"name":"Avadi Army Colony Road","lat":13.1143,"lon":80.0998},
        {"name":"Veppampattu Outer Ring Road","lat":13.1784,"lon":79.9560},
        {"name":"Gummidipoondi Industrial Zone","lat":13.4085,"lon":80.1178},
    ],
    "Kancheepuram":[
        {"name":"Kancheepuram New Bus Stand","lat":12.8342,"lon":79.7036},
        {"name":"Walajabad NH-4 Stretch","lat":12.8049,"lon":79.8316},
        {"name":"Sriperumbudur Auto Corridor","lat":12.9695,"lon":79.9458},
        {"name":"Uthiramerur Road","lat":12.5814,"lon":79.7552},
        {"name":"Madurantakam Market Hub","lat":12.4952,"lon":79.8888},
    ],
    "Chengalpattu":[
        {"name":"GST Road NH-32 Chengalpattu","lat":12.6878,"lon":79.9750},
        {"name":"Maraimalai Nagar SIPCOT","lat":12.7894,"lon":80.0248},
        {"name":"Guduvancherry Junction","lat":12.8423,"lon":80.0581},
        {"name":"Singaperumalkoil Road","lat":12.7226,"lon":80.0060},
        {"name":"Tambaram Velachery Road","lat":12.9165,"lon":80.1271},
    ],
    "Vellore":[
        {"name":"Vellore New Bus Stand","lat":12.9202,"lon":79.1333},
        {"name":"CMC Hospital Road","lat":12.9247,"lon":79.1325},
        {"name":"Katpadi Junction NH-46","lat":12.9735,"lon":79.1444},
        {"name":"Gudiyatham Market Road","lat":12.9462,"lon":78.8680},
        {"name":"Vaniyambadi Industrial Area","lat":12.6836,"lon":78.6229},
    ],
    "Tirupattur":[
        {"name":"Tirupattur Market Road","lat":12.4975,"lon":78.5732},
        {"name":"Vaniyambadi Bus Stand","lat":12.6839,"lon":78.6208},
        {"name":"Jolarpet Railway Junction","lat":12.5707,"lon":78.5772},
        {"name":"Natrampalli Main Road","lat":12.5278,"lon":78.6763},
        {"name":"Ambur Leather Hub","lat":12.7904,"lon":78.7177},
    ],
    "Ranipet":[
        {"name":"Ranipet SIPCOT Phase-2","lat":12.9289,"lon":79.3320},
        {"name":"Walajah Town NH-232","lat":12.9213,"lon":79.3667},
        {"name":"Arcot Junction Road","lat":12.9072,"lon":79.3151},
        {"name":"Sholingur Bus Stand","lat":13.1228,"lon":79.4320},
        {"name":"Nemili NH-48 Stretch","lat":13.0791,"lon":79.7043},
    ],
    "Krishnagiri":[
        {"name":"Krishnagiri NH-44 Bypass","lat":12.5186,"lon":78.2136},
        {"name":"Hosur Toll Plaza Area","lat":12.7396,"lon":77.8253},
        {"name":"Bargur Industrial Road","lat":12.3791,"lon":78.2884},
        {"name":"Pochampalli Main Road","lat":12.5050,"lon":77.9768},
        {"name":"Denkanikottai Market","lat":12.4571,"lon":77.9965},
    ],
    "Dharmapuri":[
        {"name":"Dharmapuri New Bus Stand","lat":12.1278,"lon":78.1574},
        {"name":"Pennagaram Road","lat":11.9443,"lon":77.9934},
        {"name":"Palacode Market Junction","lat":12.1992,"lon":77.9342},
        {"name":"Harur NH Stretch","lat":12.0512,"lon":78.4811},
        {"name":"Nallampalli Commercial Hub","lat":12.2648,"lon":78.1726},
    ],
    "Tiruvannamalai":[
        {"name":"Tiruvannamalai Temple Approach","lat":12.2253,"lon":79.0747},
        {"name":"Polur Market Road","lat":12.3073,"lon":79.0827},
        {"name":"Vandavasi Junction","lat":12.4957,"lon":79.6253},
        {"name":"Arni Bus Stand","lat":12.6687,"lon":79.2860},
        {"name":"Chengam NH Stretch","lat":12.3039,"lon":78.8036},
    ],
    "Villupuram":[
        {"name":"Villupuram Junction Railway Road","lat":11.9401,"lon":79.4861},
        {"name":"Tindivanam NH-66","lat":12.2427,"lon":79.6563},
        {"name":"Gingee Fort Road","lat":12.2524,"lon":79.4162},
        {"name":"Sankarapuram Bus Stand","lat":11.7517,"lon":78.9027},
        {"name":"Kallakurichi Junction","lat":11.7379,"lon":78.9604},
    ],
    "Kallakurichi":[
        {"name":"Kallakurichi New Bus Stand","lat":11.7379,"lon":78.9604},
        {"name":"Ulundurpet NH-79","lat":11.5690,"lon":79.3286},
        {"name":"Sankarapuram Market","lat":11.7517,"lon":78.9027},
        {"name":"Chinnasalem Road","lat":11.5756,"lon":78.8592},
        {"name":"Tirukoilur Junction","lat":11.9659,"lon":79.2003},
    ],
    "Cuddalore":[
        {"name":"Cuddalore Port Road","lat":11.7454,"lon":79.7657},
        {"name":"SIPCOT Industrial Area Cuddalore","lat":11.7738,"lon":79.7424},
        {"name":"Panruti Market Road","lat":11.7700,"lon":79.5587},
        {"name":"Chidambaram Temple Corridor","lat":11.3996,"lon":79.6924},
        {"name":"Virudhachalam Junction","lat":11.5238,"lon":79.3215},
    ],
    "Namakkal":[
        {"name":"Namakkal NH-544 Truck Terminal","lat":11.2189,"lon":78.1674},
        {"name":"Tiruchengode Market","lat":11.3879,"lon":77.8946},
        {"name":"Rasipuram Bus Stand","lat":11.4577,"lon":78.1766},
        {"name":"Komarapalayam Junction","lat":11.4472,"lon":77.6919},
        {"name":"Paramathi Road","lat":11.0965,"lon":78.1085},
    ],
    "Erode":[
        {"name":"Erode Junction Railway Road","lat":11.3460,"lon":77.7153},
        {"name":"Bhavani Market Hub","lat":11.4440,"lon":77.6828},
        {"name":"Perundurai SIPCOT","lat":11.2766,"lon":77.5844},
        {"name":"Gobichettipalayam NH","lat":11.4558,"lon":77.3605},
        {"name":"Sathyamangalam Forest Road","lat":11.5030,"lon":77.2382},
    ],
    "Tirupur":[
        {"name":"Tirupur Textile Cluster Road","lat":11.1085,"lon":77.3411},
        {"name":"Avinashi NH-209","lat":11.1944,"lon":77.2671},
        {"name":"Kangayam Market Road","lat":10.9637,"lon":77.5604},
        {"name":"Dharapuram Bus Stand","lat":10.7357,"lon":77.5173},
        {"name":"Palladam Industrial Hub","lat":10.9989,"lon":77.2793},
    ],
    "Nilgiris":[
        {"name":"Ooty Town Bus Stand","lat":11.4102,"lon":76.6950},
        {"name":"Coonoor Tea Estate Road","lat":11.3516,"lon":76.7943},
        {"name":"Gudalur Market Junction","lat":11.4958,"lon":76.4946},
        {"name":"Kotagiri Main Road","lat":11.4245,"lon":76.8624},
        {"name":"Masinagudi Wildlife Gate","lat":11.5675,"lon":76.6470},
    ],
    "Perambalur":[
        {"name":"Perambalur New Bus Stand","lat":11.2342,"lon":78.8822},
        {"name":"Ariyalur Road Stretch","lat":11.1404,"lon":79.0779},
        {"name":"Veppur Market Junction","lat":11.3628,"lon":79.0427},
        {"name":"Alathur NH Stretch","lat":11.4238,"lon":78.7250},
        {"name":"Kunnam Road","lat":11.3003,"lon":78.8282},
    ],
    "Ariyalur":[
        {"name":"Ariyalur Cement Factory Road","lat":11.1404,"lon":79.0779},
        {"name":"Sendurai Market","lat":11.0596,"lon":79.1435},
        {"name":"Jayankondam Bus Stand","lat":11.2042,"lon":79.3603},
        {"name":"Udayarpalayam Junction","lat":10.9863,"lon":79.3081},
        {"name":"T.Palur NH Area","lat":11.1133,"lon":79.2208},
    ],
    "Karur":[
        {"name":"Karur Textile Market Road","lat":10.9601,"lon":78.0766},
        {"name":"Kulithalai Bus Stand","lat":10.9371,"lon":78.4266},
        {"name":"Krishnarayapuram Junction","lat":10.9571,"lon":78.2261},
        {"name":"Aravakurichi Market","lat":10.8283,"lon":78.0958},
        {"name":"Paramathi Road Commercial Belt","lat":11.0965,"lon":78.1085},
    ],
    "Dindigul":[
        {"name":"Dindigul Bypass NH-44","lat":10.3624,"lon":77.9695},
        {"name":"Palani Temple Road","lat":10.4489,"lon":77.5193},
        {"name":"Natham Market Junction","lat":10.3175,"lon":78.2804},
        {"name":"Kodaikanal Hill Road Entry","lat":10.2381,"lon":77.4892},
        {"name":"Oddanchatram Market","lat":10.3547,"lon":77.7503},
    ],
    "Theni":[
        {"name":"Theni New Bus Stand","lat":10.0104,"lon":77.4770},
        {"name":"Bodinayakanur Market Road","lat":10.0097,"lon":77.3508},
        {"name":"Uthamapalayam Junction","lat":9.8074,"lon":77.3322},
        {"name":"Periyakulam NH Stretch","lat":10.1155,"lon":77.5400},
        {"name":"Cumbum Valley Entry","lat":9.7326,"lon":77.2814},
    ],
    "Virudhunagar":[
        {"name":"Virudhunagar Central Bus Stand","lat":9.5852,"lon":77.9624},
        {"name":"Sivakasi Market Hub","lat":9.4511,"lon":77.7974},
        {"name":"Rajapalayam NH-40","lat":9.4537,"lon":77.5560},
        {"name":"Aruppukottai Junction","lat":9.5119,"lon":78.0968},
        {"name":"Sattur Industrial Road","lat":9.3496,"lon":77.9144},
    ],
    "Ramanathapuram":[
        {"name":"Ramanathapuram Bus Stand","lat":9.3639,"lon":78.8395},
        {"name":"Rameswaram Temple Approach","lat":9.2885,"lon":79.3129},
        {"name":"Paramakudi Market","lat":9.5461,"lon":78.5896},
        {"name":"Keelakarai Port Road","lat":9.2419,"lon":78.7686},
        {"name":"Mudukulathur Junction","lat":9.3404,"lon":78.5180},
    ],
    "Sivaganga":[
        {"name":"Sivaganga New Bus Stand","lat":9.8453,"lon":78.4803},
        {"name":"Karaikudi Market Hub","lat":10.0740,"lon":78.7745},
        {"name":"Devakottai Junction","lat":9.9479,"lon":78.8249},
        {"name":"Tiruppattur Market Road","lat":10.1252,"lon":78.6072},
        {"name":"Manamadurai Bus Stand","lat":9.6846,"lon":78.4672},
    ],
    "Pudukottai":[
        {"name":"Pudukottai New Bus Stand","lat":10.3797,"lon":78.8209},
        {"name":"Aranthangi Market Road","lat":10.1745,"lon":79.0717},
        {"name":"Karambakudi Junction","lat":10.4517,"lon":78.7802},
        {"name":"Alangudi NH Stretch","lat":10.3566,"lon":78.9952},
        {"name":"Thirumayam Fort Road","lat":10.2614,"lon":78.7485},
    ],
    "Thanjavur":[
        {"name":"Thanjavur Big Temple Approach","lat":10.7870,"lon":79.1378},
        {"name":"Kumbakonam Market Hub","lat":10.9617,"lon":79.3882},
        {"name":"Papanasam Bus Stand","lat":10.9259,"lon":79.2712},
        {"name":"Pattukkottai Junction","lat":10.4282,"lon":79.3197},
        {"name":"Orathanadu Road","lat":10.6576,"lon":79.2124},
    ],
    "Tiruvarur":[
        {"name":"Tiruvarur New Bus Stand","lat":10.7680,"lon":79.6363},
        {"name":"Needamangalam Road","lat":10.8558,"lon":79.4531},
        {"name":"Mannargudi Market Hub","lat":10.6679,"lon":79.4522},
        {"name":"Thiruthuraipoondi Junction","lat":10.5190,"lon":79.6270},
        {"name":"Papanasam–Tiruvarur NH","lat":10.9259,"lon":79.2712},
    ],
    "Nagapattinam":[
        {"name":"Nagapattinam Port Road","lat":10.7631,"lon":79.8427},
        {"name":"Vedaranyam Salt Farm Road","lat":10.3789,"lon":79.8504},
        {"name":"Sirkazhi Market Junction","lat":11.2348,"lon":79.7468},
        {"name":"Tharangambadi Coastal Road","lat":11.0159,"lon":79.8536},
        {"name":"Mayiladuthurai NH Stretch","lat":11.1018,"lon":79.6522},
    ],
    "Mayiladuthurai":[
        {"name":"Mayiladuthurai Railway Junction","lat":11.1018,"lon":79.6522},
        {"name":"Sirkazhi Bus Stand","lat":11.2348,"lon":79.7468},
        {"name":"Poompuhar Coastal Road","lat":11.1024,"lon":79.8458},
        {"name":"Sirkali Market Hub","lat":11.2280,"lon":79.7460},
        {"name":"Papanasam NH Stretch","lat":10.9259,"lon":79.2712},
    ],
    "Thoothukudi":[
        {"name":"Thoothukudi Port Gate","lat":8.7642,"lon":78.1348},
        {"name":"Kovilpatti Market Road","lat":9.1719,"lon":77.8680},
        {"name":"Eral Industrial Area","lat":8.7217,"lon":77.9830},
        {"name":"Ottapidaram Junction","lat":8.6887,"lon":77.9577},
        {"name":"Kayathar Road","lat":8.9461,"lon":77.8617},
    ],
    "Tirunelveli":[
        {"name":"Tirunelveli Junction Railway Road","lat":8.7139,"lon":77.7567},
        {"name":"Palayamkottai Market Hub","lat":8.7196,"lon":77.7353},
        {"name":"Nanguneri NH-44","lat":8.4971,"lon":77.6582},
        {"name":"Ambasamudram Road","lat":8.7004,"lon":77.4558},
        {"name":"Cheranmahadevi Junction","lat":8.6921,"lon":77.5671},
    ],
    "Tenkasi":[
        {"name":"Tenkasi Central Bus Stand","lat":8.9597,"lon":77.3152},
        {"name":"Courtallam Waterfall Road","lat":8.9335,"lon":77.2755},
        {"name":"Sankarankovil Market","lat":9.1699,"lon":77.5434},
        {"name":"Sivagiri Junction","lat":9.2050,"lon":77.4356},
        {"name":"Kadayanallur NH Stretch","lat":9.0836,"lon":77.3430},
    ],
    "Kanyakumari":[
        {"name":"Kanyakumari Tourist Hub","lat":8.0883,"lon":77.5385},
        {"name":"Nagercoil Main Road","lat":8.1775,"lon":77.4319},
        {"name":"Thuckalay Junction","lat":8.2498,"lon":77.3234},
        {"name":"Colachel Port Road","lat":8.1772,"lon":77.2602},
        {"name":"Marthandam Market Hub","lat":8.3081,"lon":77.2144},
    ],
}


def make_google_maps_iframe(lat, lon, zoom=12, label=""):
    """Generate a Google Maps embed iframe centered on coordinates."""
    src = f"https://maps.google.com/maps?q={lat},{lon}&z={zoom}&output=embed"
    return html.Iframe(
        src=src,
        style={
            "width":"100%","height":"100%","border":"none",
            "borderRadius":"10px","minHeight":"400px"
        }
    )


def make_district_map_iframe(dist_lat, dist_lon, suggestions, dist_name):
    """
    Google Maps iframe showing district center + suggested station locations.
    Uses a search query combining district + first suggestion for a pinpointed view.
    """
    top3 = suggestions[:3]
    # Build a search query: district name + Tamil Nadu
    search_q = urllib.parse.quote(f"{dist_name}, Tamil Nadu, India")
    src = f"https://maps.google.com/maps?q={search_q}&z=12&output=embed"
    return html.Div([
        html.Iframe(
            src=src,
            style={"width":"100%","height":"340px","border":"none","borderRadius":"10px"}
        ),
        # Suggested location quick-links
        html.Div([
            html.Div("📍 Open suggested locations in Google Maps:",
                     style={"fontSize":"11px","fontWeight":"600","color":C["accent"],
                            "marginBottom":"6px","marginTop":"10px"}),
            html.Div(style={"display":"flex","flexWrap":"wrap","gap":"6px"},children=[
                html.A(
                    f"📌 {s['name']}",
                    href=f"https://www.google.com/maps/search/?api=1&query={urllib.parse.quote(s['name']+', '+dist_name+', Tamil Nadu')}",
                    target="_blank",
                    style={
                        "fontSize":"11px","padding":"4px 10px","borderRadius":"20px",
                        "background":"rgba(0,229,176,0.10)","border":"1px solid rgba(0,229,176,0.30)",
                        "color":C["accent"],"textDecoration":"none","whiteSpace":"nowrap",
                        "cursor":"pointer"
                    }
                ) for s in top3
            ]),
        ])
    ])


def make_tn_overview_map(dff):
    """
    Google Maps embed showing Tamil Nadu overview centered at TN centroid,
    plus clickable links for each district.
    """
    src = "https://maps.google.com/maps?q=Tamil+Nadu,+India&z=7&output=embed"
    top5 = dff.nlargest(5, "clps")
    links = []
    for _, row in top5.iterrows():
        q = urllib.parse.quote(f"{row['district']}, Tamil Nadu, India")
        href = f"https://www.google.com/maps/search/?api=1&query={q}"
        col = C["red"] if row["clps"] > 0.82 else C["orange"] if row["clps"] > 0.70 else C["yellow"]
        links.append(html.A(
            f"📌 {row['district']} (CLPS {row['clps']:.2f})",
            href=href, target="_blank",
            style={"fontSize":"11px","color":col,"display":"block",
                   "marginBottom":"4px","textDecoration":"none",
                   "padding":"4px 8px","borderRadius":"6px",
                   "background":"rgba(255,255,255,0.04)",
                   "border":f"1px solid rgba(255,255,255,0.08)"}
        ))
    return html.Div([
        html.Iframe(src=src, style={"width":"100%","height":"480px","border":"none","borderRadius":"10px"}),
        html.Div([
            html.Div("🔴 Top Priority Districts — click to open in Google Maps",
                     style={"fontSize":"11px","fontWeight":"600","color":C["muted"],
                            "marginTop":"10px","marginBottom":"8px"}),
            *links,
        ])
    ])


def card(label,val,sub="",col=None):
    col=col or C["accent"]
    return html.Div([
        html.Div(label,style={"fontFamily":"monospace","fontSize":"10px","color":C["muted"],"letterSpacing":"1.5px","textTransform":"uppercase","marginBottom":"6px"}),
        html.Div(val,style={"fontSize":"26px","fontWeight":"800","color":col,"letterSpacing":"-1px","lineHeight":"1"}),
        html.Div(sub,style={"fontSize":"11px","color":C["muted"],"marginTop":"4px"}),
    ],style={"background":C["card"],"border":f"1px solid {C['border']}","borderRadius":"14px","padding":"16px 18px","borderTop":f"3px solid {col}"})


app=dash.Dash(__name__,title="VoltMap TN — Python BI",meta_tags=[{"name":"viewport","content":"width=device-width,initial-scale=1"}])

app.layout=html.Div(style={"background":C["bg"],"minHeight":"100vh","fontFamily":"'Outfit','Segoe UI',sans-serif","color":C["text"]},children=[
    # HEADER
    html.Div(style={"background":"#0b0f1a","borderBottom":f"1px solid {C['border']}","padding":"0 28px","height":"58px","display":"flex","alignItems":"center","gap":"12px"},children=[
        html.Div("⚡",style={"background":C["accent"],"width":"30px","height":"30px","borderRadius":"8px","display":"flex","alignItems":"center","justifyContent":"center","fontSize":"15px"}),
        html.Span("VoltMap TN",style={"fontSize":"17px","fontWeight":"800","letterSpacing":"-.5px"}),
        html.Span("Python BI Platform · 38 Districts",style={"fontSize":"12px","color":C["muted"]}),
        html.Div(style={"marginLeft":"auto","display":"flex","gap":"8px"},children=[
            html.Div("Plotly Dash",style={"fontFamily":"monospace","fontSize":"10px","background":"rgba(61,142,255,0.12)","color":C["blue"],"padding":"4px 10px","borderRadius":"20px","border":f"1px solid rgba(61,142,255,0.25)"}),
            html.Div("Tamil Nadu · CLPS Algorithm",style={"fontFamily":"monospace","fontSize":"10px","color":C["muted"]}),
        ]),
    ]),
    # TABS
    dcc.Tabs(id="tabs",value="overview",colors={"border":C["border"],"primary":C["accent"],"background":"#0b0f1a"},children=[
        dcc.Tab(label="📊 Overview",       value="overview",style={"color":C["muted"],"background":"#0b0f1a","border":"none","padding":"11px 18px","fontSize":"13px"},selected_style={"color":C["accent"],"background":C["bg"],"border":"none","borderBottom":f"2px solid {C['accent']}","padding":"11px 18px","fontSize":"13px","fontWeight":"600"}),
        dcc.Tab(label="△ Gap Analysis",    value="gap",     style={"color":C["muted"],"background":"#0b0f1a","border":"none","padding":"11px 18px","fontSize":"13px"},selected_style={"color":C["accent"],"background":C["bg"],"border":"none","borderBottom":f"2px solid {C['accent']}","padding":"11px 18px","fontSize":"13px","fontWeight":"600"}),
        dcc.Tab(label="🗺 Geo Map",        value="geo",     style={"color":C["muted"],"background":"#0b0f1a","border":"none","padding":"11px 18px","fontSize":"13px"},selected_style={"color":C["accent"],"background":C["bg"],"border":"none","borderBottom":f"2px solid {C['accent']}","padding":"11px 18px","fontSize":"13px","fontWeight":"600"}),
        dcc.Tab(label="★ Recommendations", value="reco",    style={"color":C["muted"],"background":"#0b0f1a","border":"none","padding":"11px 18px","fontSize":"13px"},selected_style={"color":C["accent"],"background":C["bg"],"border":"none","borderBottom":f"2px solid {C['accent']}","padding":"11px 18px","fontSize":"13px","fontWeight":"600"}),
        dcc.Tab(label="↗ EV Trends",       value="trends",  style={"color":C["muted"],"background":"#0b0f1a","border":"none","padding":"11px 18px","fontSize":"13px"},selected_style={"color":C["accent"],"background":C["bg"],"border":"none","borderBottom":f"2px solid {C['accent']}","padding":"11px 18px","fontSize":"13px","fontWeight":"600"}),
        dcc.Tab(label="⚡ District Finder", value="finder",  style={"color":C["muted"],"background":"#0b0f1a","border":"none","padding":"11px 18px","fontSize":"13px"},selected_style={"color":C["accent"],"background":C["bg"],"border":"none","borderBottom":f"2px solid {C['accent']}","padding":"11px 18px","fontSize":"13px","fontWeight":"600"}),
    ]),
    # FILTERS
    html.Div(style={"background":"#0b0f1a","borderBottom":f"1px solid {C['border']}","padding":"10px 24px","display":"flex","gap":"20px","alignItems":"center","flexWrap":"wrap"},children=[
        html.Div("Filters",style={"fontFamily":"monospace","fontSize":"9px","color":C["muted"],"letterSpacing":"2px","textTransform":"uppercase"}),
        html.Div([html.Label("Region ",style={"fontSize":"11px","color":C["muted"]}),dcc.Dropdown(id="f-region",options=[{"label":"All Regions","value":"ALL"}]+[{"label":r,"value":r} for r in sorted(df["region"].unique())],value="ALL",clearable=False,style={"width":"160px","fontSize":"12px"})],style={"display":"flex","alignItems":"center","gap":"6px"}),
        html.Div([html.Label("Priority ",style={"fontSize":"11px","color":C["muted"]}),dcc.Dropdown(id="f-priority",options=[{"label":"All","value":"ALL"},{"label":"Critical+","value":"Critical+"},{"label":"Critical","value":"Critical"},{"label":"High","value":"High"},{"label":"Medium","value":"Medium"}],value="ALL",clearable=False,style={"width":"130px","fontSize":"12px"})],style={"display":"flex","alignItems":"center","gap":"6px"}),
        html.Div([html.Label("Min EVs: ",style={"fontSize":"11px","color":C["muted"]}),dcc.Slider(id="f-evs",min=0,max=50000,step=1000,value=0,marks={0:"0",25000:"25k",50000:"50k"},tooltip={"placement":"bottom"},included=False)],style={"display":"flex","alignItems":"center","gap":"8px","flex":"1","maxWidth":"280px"}),
    ]),
    html.Div(id="content",style={"padding":"20px 24px"}),
])

def filt(region,priority,min_evs):
    d=df.copy()
    if region!="ALL": d=d[d["region"]==region]
    if priority!="ALL": d=d[d["priority"]==priority]
    return d[d["evs"]>=(min_evs or 0)]

@app.callback(Output("content","children"),Input("tabs","value"),Input("f-region","value"),Input("f-priority","value"),Input("f-evs","value"))
def render(tab,region,priority,min_evs):
    dff=filt(region,priority,min_evs)
    if tab=="overview": return overview(dff)
    if tab=="gap":      return gap(dff)
    if tab=="geo":      return geo(dff)
    if tab=="reco":     return reco(dff)
    if tab=="trends":   return trends(dff)
    if tab=="finder":   return finder()
    return overview(dff)

def overview(dff):
    tot_ev=dff["evs"].sum(); tot_co=dff["connectors"].sum()
    ratio=round(tot_ev/max(tot_co,1)); crit=int((dff["priority"].isin(["Critical","Critical+"])).sum())
    t12=dff.nlargest(12,"evs")
    fig1=go.Figure()
    fig1.add_trace(go.Bar(name="EVs",x=t12["district"],y=t12["evs"],marker_color=C["accent"],marker_cornerradius=4))
    fig1.add_trace(go.Bar(name="Connectors×10",x=t12["district"],y=t12["connectors"]*10,marker_color=C["blue"],marker_cornerradius=4))
    fig1.update_layout(**PL,barmode="group",height=280,title="EV Registrations vs Connectors · Top 12",title_font_size=13)
    pc=dff["priority"].value_counts().reset_index(); pc.columns=["priority","count"]
    fig2=px.pie(pc,names="priority",values="count",color="priority",color_discrete_map=PCOL,hole=0.60,title="Districts by Priority")
    fig2.update_layout(**PL,height=250,title_font_size=13)
    fig2.update_traces(textinfo="percent+label",textfont_size=10)
    fig3=px.scatter(dff,x="ev_density",y="ids",size="evs",color="region",color_discrete_map=RCOL,hover_name="district",hover_data={"evs":True,"connectors":True,"clps":True},title="EV Density vs Infrastructure Deficit Score",labels={"ev_density":"EV Density (per 1k pop)","ids":"IDS Score"})
    fig3.update_layout(**PL,height=260,title_font_size=13)
    return html.Div([
        html.Div(style={"display":"grid","gridTemplateColumns":"repeat(5,1fr)","gap":"12px","marginBottom":"16px"},children=[
            card("Total EVs (TN)",f"{tot_ev:,}","all selected districts",C["accent"]),
            card("Public Connectors",f"{tot_co:,}","↑ 8.1% YoY",C["blue"]),
            card("EV:Charger Ratio",f"1:{ratio}","target is 1:8",C["orange"]),
            card("Critical Zones",str(crit),"districts flagged",C["red"]),
            card("Connectors Needed",f"{int(dff['deficit'].sum()):,}","to hit 1:8 ratio",C["yellow"]),
        ]),
        html.Div(style={"display":"grid","gridTemplateColumns":"2fr 1fr","gap":"12px","marginBottom":"12px"},children=[
            html.Div(dcc.Graph(figure=fig1,config={"displayModeBar":False}),style={"background":C["card"],"borderRadius":"14px","border":f"1px solid {C['border']}","padding":"4px"}),
            html.Div(dcc.Graph(figure=fig2,config={"displayModeBar":False}),style={"background":C["card"],"borderRadius":"14px","border":f"1px solid {C['border']}","padding":"4px"}),
        ]),
        html.Div(dcc.Graph(figure=fig3,config={"displayModeBar":False}),style={"background":C["card"],"borderRadius":"14px","border":f"1px solid {C['border']}","padding":"4px"}),
    ])

def gap(dff):
    sd=dff.sort_values("clps",ascending=True)
    colors=[PCOL.get(str(p),C["muted"]) for p in sd["priority"]]
    fig1=go.Figure(go.Bar(x=sd["clps"],y=sd["district"],orientation="h",marker_color=colors,marker_cornerradius=3,customdata=sd[["evs","connectors","priority"]].values,hovertemplate="<b>%{y}</b><br>CLPS: %{x:.2f}<br>EVs: %{customdata[0]:,}<br>Connectors: %{customdata[1]}<br>Priority: %{customdata[2]}<extra></extra>"))
    fig1.update_layout(**PL,title="CLPS Score by District",height=max(380,len(sd)*16),title_font_size=13,xaxis=dict(range=[0,1],gridcolor="rgba(255,255,255,0.06)"),yaxis=dict(gridcolor="rgba(0,0,0,0)"))
    fig2=go.Figure(data=go.Heatmap(z=[dff["edi"].tolist(),dff["ids"].tolist(),dff["tw"].tolist()],x=dff["district"].tolist(),y=["EDI","IDS","TW"],colorscale=[[0,"#1a1f2e"],[0.5,"#ff8c42"],[1,"#ff4d6a"]],text=[[f"{v:.2f}" for v in dff["edi"]],[f"{v:.2f}" for v in dff["ids"]],[f"{v:.2f}" for v in dff["tw"]]],texttemplate="%{text}",showscale=True,hovertemplate="District: %{x}<br>%{y}: %{z:.2f}<extra></extra>"))
    fig2.update_layout(**PL,title="Score Heatmap (EDI · IDS · TW)",height=190,title_font_size=13,xaxis=dict(tickangle=-45,tickfont=dict(size=9)))
    tbl=dff[["district","region","evs","connectors","clps","priority","deficit"]].sort_values("clps",ascending=False).copy()
    tbl.columns=["District","Region","EVs","Connectors","CLPS","Priority","Connectors Needed"]
    TBL_STYLE={"background":C["card"],"color":C["text"],"border":f"1px solid {C['border']}","padding":"8px 12px","fontSize":"12px","fontFamily":"Outfit,sans-serif"}
    return html.Div([
        html.Div(style={"display":"grid","gridTemplateColumns":"2fr 1fr","gap":"12px","marginBottom":"12px"},children=[
            html.Div(html.Div(dcc.Graph(figure=fig1,config={"displayModeBar":False}),style={"overflowY":"auto","maxHeight":"460px"}),style={"background":C["card"],"borderRadius":"14px","border":f"1px solid {C['border']}","padding":"4px"}),
            html.Div(dcc.Graph(figure=fig2,config={"displayModeBar":False}),style={"background":C["card"],"borderRadius":"14px","border":f"1px solid {C['border']}","padding":"4px","alignSelf":"start"}),
        ]),
        html.Div([
            html.Div("District gap data table",style={"fontSize":"14px","fontWeight":"700","marginBottom":"12px"}),
            dash_table.DataTable(data=tbl.to_dict("records"),columns=[{"name":c,"id":c} for c in tbl.columns],sort_action="native",filter_action="native",page_size=15,style_table={"overflowX":"auto"},style_cell=TBL_STYLE,style_header={"background":"#0b0f1a","color":C["accent"],"fontWeight":"600","fontSize":"11px","letterSpacing":"0.5px","textTransform":"uppercase","border":f"1px solid {C['border']}"},style_data_conditional=[{"if":{"filter_query":'{Priority} = "Critical+"'},"color":C["red"]},{"if":{"filter_query":'{Priority} = "Critical"'},"color":C["orange"]},{"if":{"filter_query":'{Priority} = "High"'},"color":C["yellow"]},{"if":{"filter_query":'{Priority} = "Medium"'},"color":C["accent"]},{"if":{"row_index":"odd"},"background":"#151b28"}]),
        ],style={"background":C["card"],"borderRadius":"14px","border":f"1px solid {C['border']}","padding":"18px"}),
    ])

def geo(dff):
    # ── Plotly scatter-mapbox (CLPS heatmap) ──
    fig=px.scatter_mapbox(dff,lat="lat",lon="lon",size="evs",color="clps",
        color_continuous_scale=["#1a1f2e","#ffd166","#ff8c42","#ff4d6a"],
        range_color=[0.3,1.0],hover_name="district",
        hover_data={"evs":True,"connectors":True,"clps":True,"priority":True,"lat":False,"lon":False},
        size_max=40,zoom=6.5,center={"lat":10.8,"lon":78.6},
        mapbox_style="carto-darkmatter",
        title="EV Demand Heatmap — Tamil Nadu · CLPS Score",labels={"clps":"CLPS"})
    fig.update_layout(paper_bgcolor="rgba(0,0,0,0)",plot_bgcolor="rgba(0,0,0,0)",
        font=dict(family="Outfit,sans-serif",color=C["text"]),
        margin=dict(l=0,r=0,t=40,b=0),height=480,
        coloraxis_colorbar=dict(title="CLPS",tickfont=dict(color=C["text"]),
            titlefont=dict(color=C["text"]),bgcolor="rgba(26,31,46,0.9)"),
        title_font=dict(size=13,color=C["text"]))
    top5=dff.nlargest(5,"clps")[["district","clps","evs","connectors","priority"]].reset_index(drop=True)

    # ── Google Maps district quick-links ──
    district_links = []
    for _,row in dff.sort_values("clps",ascending=False).iterrows():
        q = urllib.parse.quote(f"{row['district']}, Tamil Nadu, India")
        href = f"https://www.google.com/maps/search/?api=1&query={q}"
        col = C["red"] if row["clps"]>0.82 else C["orange"] if row["clps"]>0.70 else C["yellow"] if row["clps"]>0.55 else C["accent"]
        district_links.append(html.A(
            f"📌 {row['district']}",
            href=href, target="_blank",
            style={"fontSize":"10px","color":col,"textDecoration":"none",
                   "padding":"3px 8px","borderRadius":"12px",
                   "background":"rgba(255,255,255,0.04)",
                   "border":f"1px solid {col}33",
                   "whiteSpace":"nowrap"}
        ))

    return html.Div([
        # Row 1: Plotly map + top-5 sidebar
        html.Div(style={"display":"grid","gridTemplateColumns":"3fr 1fr","gap":"14px","marginBottom":"14px"},children=[
            html.Div(dcc.Graph(figure=fig,config={"displayModeBar":True}),
                     style={"background":C["card"],"borderRadius":"14px","border":f"1px solid {C['border']}","padding":"4px"}),
            html.Div([
                html.Div("Top 5 Priority Sites",style={"fontSize":"14px","fontWeight":"700","marginBottom":"14px"}),
                *[html.Div([
                    html.Div(style={"display":"flex","justifyContent":"space-between","marginBottom":"4px"},children=[
                        html.Span(r["district"],style={"fontSize":"13px","fontWeight":"600"}),
                        html.Span(f"{r['clps']:.2f}",style={"fontFamily":"monospace","fontSize":"14px",
                            "color":C["red"] if r["clps"]>0.82 else C["orange"],"fontWeight":"700"}),
                    ]),
                    html.Div(style={"height":"4px","background":"#0b0f1a","borderRadius":"2px",
                        "overflow":"hidden","marginBottom":"3px"},children=[
                        html.Div(style={"height":"100%","width":f"{r['clps']*100:.0f}%",
                            "background":C["red"] if r["clps"]>0.82 else C["orange"],"borderRadius":"2px"})]),
                    html.Div(f"{r['evs']:,} EVs · {r['connectors']} connectors",
                             style={"fontSize":"10px","color":C["muted"],"marginBottom":"4px"}),
                    html.A("🗺 Open in Google Maps",
                           href=f"https://www.google.com/maps/search/?api=1&query={urllib.parse.quote(r['district']+', Tamil Nadu, India')}",
                           target="_blank",
                           style={"fontSize":"10px","color":C["blue"],"textDecoration":"none",
                                  "marginBottom":"12px","display":"block"}),
                ],style={"borderBottom":f"1px solid {C['border']}","paddingBottom":"10px","marginBottom":"10px"}) for _,r in top5.iterrows()],
            ],style={"background":C["card"],"borderRadius":"14px","border":f"1px solid {C['border']}","padding":"18px","alignSelf":"start"}),
        ]),
        # Row 2: Real Google Maps iframe + district pins
        html.Div(style={"display":"grid","gridTemplateColumns":"2fr 1fr","gap":"14px"},children=[
            html.Div([
                html.Div("🗺 Live Google Maps — Tamil Nadu EV Districts",
                         style={"fontSize":"13px","fontWeight":"700","marginBottom":"10px","padding":"4px 4px 0 4px"}),
                html.Iframe(
                    src="https://maps.google.com/maps?q=Tamil+Nadu,+India&z=7&output=embed",
                    style={"width":"100%","height":"460px","border":"none","borderRadius":"10px"}
                ),
            ],style={"background":C["card"],"borderRadius":"14px","border":f"1px solid {C['border']}","padding":"14px"}),
            html.Div([
                html.Div("📌 All Districts — Open in Maps",
                         style={"fontSize":"13px","fontWeight":"700","marginBottom":"10px"}),
                html.Div("Click any district to view its real location on Google Maps:",
                         style={"fontSize":"11px","color":C["muted"],"marginBottom":"10px"}),
                html.Div(style={"display":"flex","flexWrap":"wrap","gap":"6px","maxHeight":"440px","overflowY":"auto"},
                         children=district_links),
            ],style={"background":C["card"],"borderRadius":"14px","border":f"1px solid {C['border']}","padding":"18px","alignSelf":"start"}),
        ]),
    ])

def reco(dff):
    t10=dff.nlargest(10,"clps").reset_index(drop=True)
    t10["rank"]=range(1,len(t10)+1)
    pal=[C["accent"],C["blue"],C["orange"]]
    fig1=go.Figure()
    for i,(_,r) in enumerate(t10.head(3).iterrows()):
        fig1.add_trace(go.Scatterpolar(r=[r["edi"],r["ids"],r["tw"]],theta=["EV Density","Infra Deficit","Traffic"],fill="toself",name=r["district"],line_color=pal[i],fillcolor=pal[i]+"22"))
    fig1.update_layout(**PL,title="Score Breakdown — Top 3 Sites",polar=dict(bgcolor="rgba(0,0,0,0)",radialaxis=dict(visible=True,range=[0,1],gridcolor="rgba(255,255,255,0.1)",color=C["muted"]),angularaxis=dict(color=C["text"])),height=320,title_font_size=13)
    fig2=px.bar(t10,x="district",y="clps",color="priority",color_discrete_map=PCOL,title="CLPS Score — Top 10 Sites",labels={"clps":"CLPS Score"})
    fig2.update_layout(**PL,height=280,title_font_size=13,yaxis=dict(range=[0,1],gridcolor="rgba(255,255,255,0.06)"))
    fig2.update_traces(marker_cornerradius=4)
    tbl=t10[["rank","district","region","evs","connectors","edi","ids","tw","clps","priority"]].copy()
    tbl.columns=["Rank","District","Region","EVs","Connectors","EDI","IDS","TW","CLPS","Priority"]
    TBL_STYLE={"background":C["card"],"color":C["text"],"border":f"1px solid {C['border']}","padding":"8px 12px","fontSize":"12px"}

    # Google Maps for top recommended district
    top_dist = t10.iloc[0]["district"]
    top_suggestions = STATION_SUGGESTIONS.get(top_dist, [])
    map_section = html.Div([
        html.Div(f"🗺 Live Map — #{1} Recommended: {top_dist}",
                 style={"fontSize":"13px","fontWeight":"700","marginBottom":"10px"}),
        make_district_map_iframe(
            t10.iloc[0]["lat"] if "lat" in t10.columns else df[df["district"]==top_dist].iloc[0]["lat"],
            t10.iloc[0]["lon"] if "lon" in t10.columns else df[df["district"]==top_dist].iloc[0]["lon"],
            top_suggestions, top_dist
        ),
    ],style={"background":C["card"],"borderRadius":"14px","border":f"1px solid {C['border']}","padding":"14px","marginBottom":"14px"})

    return html.Div([
        html.Div(style={"display":"grid","gridTemplateColumns":"1fr 1fr","gap":"12px","marginBottom":"12px"},children=[
            html.Div(dcc.Graph(figure=fig2,config={"displayModeBar":False}),style={"background":C["card"],"borderRadius":"14px","border":f"1px solid {C['border']}","padding":"4px"}),
            html.Div(dcc.Graph(figure=fig1,config={"displayModeBar":False}),style={"background":C["card"],"borderRadius":"14px","border":f"1px solid {C['border']}","padding":"4px"}),
        ]),
        map_section,
        html.Div([
            html.Div("Recommended station sites — full table",style={"fontSize":"14px","fontWeight":"700","marginBottom":"12px"}),
            dash_table.DataTable(data=tbl.to_dict("records"),columns=[{"name":c,"id":c} for c in tbl.columns],sort_action="native",style_table={"overflowX":"auto"},style_cell=TBL_STYLE,style_header={"background":"#0b0f1a","color":C["accent"],"fontWeight":"600","fontSize":"11px","textTransform":"uppercase","border":f"1px solid {C['border']}"},style_data_conditional=[{"if":{"row_index":0},"fontWeight":"600"},{"if":{"row_index":"odd"},"background":"#151b28"},{"if":{"filter_query":'{Priority} = "Critical+"'},"color":C["red"]},{"if":{"filter_query":'{Priority} = "Critical"'},"color":C["orange"]}])
        ],style={"background":C["card"],"borderRadius":"14px","border":f"1px solid {C['border']}","padding":"18px"}),
    ])

def trends(dff=None):
    if dff is None: dff=df
    fig1=go.Figure()
    fig1.add_trace(go.Scatter(x=df_trend["year"],y=df_trend["evs"],name="EV Registrations",line=dict(color=C["accent"],width=2.5),mode="lines+markers",marker=dict(size=7)))
    fig1.add_trace(go.Bar(x=df_trend["year"],y=df_trend["connectors"],name="Connectors",marker_color=C["blue"],marker_cornerradius=4,yaxis="y2"))
    fig1.add_trace(go.Scatter(x=df_trend["year"],y=df_trend["target"],name="Target (1:8)",line=dict(color=C["red"],width=1.5,dash="dash")))
    fig1.update_layout(**PL,title="Tamil Nadu EV Adoption vs Infrastructure 2019–2024",height=320,title_font_size=13,yaxis=dict(title="EV Registrations"),yaxis2=dict(title="Connectors",overlaying="y",side="right",gridcolor="rgba(0,0,0,0)"),legend=dict(orientation="h",yanchor="bottom",y=1.02))
    yrs=years[1:]; evg=[round((trend_evs[i]-trend_evs[i-1])/trend_evs[i-1]*100,1) for i in range(1,len(years))]; cog=[round((trend_conn[i]-trend_conn[i-1])/trend_conn[i-1]*100,1) for i in range(1,len(years))]
    dg=pd.DataFrame({"year":yrs,"EV Growth %":evg,"Connector Growth %":cog})
    fig2=go.Figure()
    fig2.add_trace(go.Bar(x=dg["year"],y=dg["EV Growth %"],name="EV Growth %",marker_color=C["accent"],marker_cornerradius=4))
    fig2.add_trace(go.Bar(x=dg["year"],y=dg["Connector Growth %"],name="Connector Growth %",marker_color=C["blue"],marker_cornerradius=4))
    fig2.update_layout(**PL,barmode="group",title="Year-on-Year Growth Rate",height=270,title_font_size=13)
    rt=dff.groupby("region")["evs"].sum().reset_index().sort_values("evs",ascending=False)
    fig3=px.bar(rt,x="region",y="evs",color="region",color_discrete_map=RCOL,title="EV Distribution by Region (Filtered)",labels={"evs":"Total EVs"})
    fig3.update_layout(**PL,height=250,showlegend=False,title_font_size=13)
    fig3.update_traces(marker_cornerradius=4)
    return html.Div([
        html.Div(dcc.Graph(figure=fig1,config={"displayModeBar":False}),style={"background":C["card"],"borderRadius":"14px","border":f"1px solid {C['border']}","padding":"4px","marginBottom":"12px"}),
        html.Div(style={"display":"grid","gridTemplateColumns":"1fr 1fr","gap":"12px"},children=[
            html.Div(dcc.Graph(figure=fig2,config={"displayModeBar":False}),style={"background":C["card"],"borderRadius":"14px","border":f"1px solid {C['border']}","padding":"4px"}),
            html.Div(dcc.Graph(figure=fig3,config={"displayModeBar":False}),style={"background":C["card"],"borderRadius":"14px","border":f"1px solid {C['border']}","padding":"4px"}),
        ]),
    ])

def finder():
    return html.Div(style={"display":"grid","gridTemplateColumns":"280px 1fr","gap":"18px"},children=[
        html.Div([
            html.Div("Select district",style={"fontSize":"14px","fontWeight":"700","marginBottom":"10px"}),
            dcc.Dropdown(id="fd",options=[{"label":d,"value":d} for d in sorted(df["district"])],value="Tiruchirappalli",clearable=False,style={"fontSize":"13px","marginBottom":"18px"}),
            html.Div("Adjust weights",style={"fontSize":"14px","fontWeight":"700","marginBottom":"10px"}),
            html.Div([html.Div(style={"display":"flex","justifyContent":"space-between"},children=[html.Label("EV Density (EDI)",style={"fontSize":"12px","color":C["muted"]}),html.Span(id="ledi",style={"fontFamily":"monospace","fontSize":"12px","color":C["accent"]})]),dcc.Slider(id="wedi",min=0,max=100,step=5,value=40,marks={0:"0",50:"50",100:"100"},tooltip={"placement":"bottom"})],style={"marginBottom":"14px"}),
            html.Div([html.Div(style={"display":"flex","justifyContent":"space-between"},children=[html.Label("Infra Deficit (IDS)",style={"fontSize":"12px","color":C["muted"]}),html.Span(id="lids",style={"fontFamily":"monospace","fontSize":"12px","color":C["accent"]})]),dcc.Slider(id="wids",min=0,max=100,step=5,value=45,marks={0:"0",50:"50",100:"100"},tooltip={"placement":"bottom"})],style={"marginBottom":"14px"}),
            html.Div([html.Div(style={"display":"flex","justifyContent":"space-between"},children=[html.Label("Traffic Weight (TW)",style={"fontSize":"12px","color":C["muted"]}),html.Span(id="ltw",style={"fontFamily":"monospace","fontSize":"12px","color":C["accent"]})]),dcc.Slider(id="wtw",min=0,max=100,step=5,value=15,marks={0:"0",50:"50",100:"100"},tooltip={"placement":"bottom"})]),
            html.Div(style={"marginTop":"20px","padding":"12px","background":"rgba(0,229,176,0.06)","borderRadius":"10px","border":"1px solid rgba(0,229,176,0.15)"},children=[
                html.Div("ℹ️ Map Tips",style={"fontSize":"11px","fontWeight":"700","color":C["accent"],"marginBottom":"6px"}),
                html.Div("• District map loads on selection",style={"fontSize":"10px","color":C["muted"],"marginBottom":"2px"}),
                html.Div("• Click 📌 pins to open exact location",style={"fontSize":"10px","color":C["muted"],"marginBottom":"2px"}),
                html.Div("• Links open in Google Maps app",style={"fontSize":"10px","color":C["muted"]}),
            ]),
        ],style={"background":C["card"],"borderRadius":"14px","border":f"1px solid {C['border']}","padding":"20px"}),
        html.Div(id="fr",style={"background":C["card"],"borderRadius":"14px","border":f"1px solid {C['border']}","padding":"20px"}),
    ])

@app.callback(
    Output("fr","children"),Output("ledi","children"),Output("lids","children"),Output("ltw","children"),
    Input("fd","value"),Input("wedi","value"),Input("wids","value"),Input("wtw","value")
)
def upd_finder(dist,we,wi,wt):
    r=df[df["district"]==dist].iloc[0]
    clps=round((we/100)*r["edi"]+(wi/100)*r["ids"]+(wt/100)*r["tw"],3)
    ratio=round(r["evs"]/max(r["connectors"],1),1)
    deficit=max(0,int(r["evs"]/8-r["connectors"]))
    pcol=C["red"] if clps>0.82 else C["orange"] if clps>0.70 else C["yellow"] if clps>0.55 else C["accent"]
    plab="Critical+" if clps>0.82 else "Critical" if clps>0.70 else "High" if clps>0.55 else "Medium"

    fig_g=go.Figure(go.Indicator(
        mode="gauge+number+delta",value=clps,
        number={"font":{"color":C["accent"],"size":36}},
        delta={"reference":0.7,"valueformat":".2f","increasing":{"color":C["red"]},"decreasing":{"color":C["accent"]}},
        title={"text":f"CLPS · {dist}","font":{"color":C["text"],"size":13}},
        gauge={"axis":{"range":[0,1],"tickcolor":C["muted"],"tickfont":{"color":C["muted"]}},
               "bar":{"color":C["accent"]},"bgcolor":"#0b0f1a","borderwidth":0,
               "steps":[{"range":[0,0.55],"color":"#1a1f2e"},{"range":[0.55,0.70],"color":"#252010"},
                        {"range":[0.70,0.82],"color":"#251808"},{"range":[0.82,1.0],"color":"#250808"}],
               "threshold":{"line":{"color":C["red"],"width":3},"value":0.82}}))
    fig_g.update_layout(paper_bgcolor="rgba(0,0,0,0)",font=dict(family="Outfit,sans-serif"),height=240,margin=dict(l=20,r=20,t=40,b=10))

    fig_r=go.Figure(go.Scatterpolar(
        r=[r["edi"],r["ids"],r["tw"],r["edi"]],
        theta=["EV Density","Infra Deficit","Traffic","EV Density"],
        fill="toself",line_color=C["accent"],fillcolor="rgba(0,229,176,0.12)",name=dist))
    fig_r.update_layout(paper_bgcolor="rgba(0,0,0,0)",font=dict(family="Outfit,sans-serif",color=C["text"]),polar=dict(bgcolor="rgba(0,0,0,0)",radialaxis=dict(visible=True,range=[0,1],gridcolor="rgba(255,255,255,0.1)",color=C["muted"])),height=220,margin=dict(l=40,r=40,t=20,b=20),showlegend=False)

    suggestions = STATION_SUGGESTIONS.get(dist, [
        {"name":f"{dist} Bus Stand","lat":r["lat"],"lon":r["lon"]},
        {"name":f"{dist} Market Road","lat":r["lat"]+0.01,"lon":r["lon"]+0.01},
        {"name":f"{dist} NH Bypass","lat":r["lat"]-0.01,"lon":r["lon"]-0.01},
    ])
    top3 = suggestions[:3]

    # Google Maps iframe centered on district
    dist_q = urllib.parse.quote(f"{dist}, Tamil Nadu, India")
    gmap_src = f"https://maps.google.com/maps?q={dist_q}&z=12&output=embed"

    # Suggested station clickable pins
    station_pins = []
    for i, s in enumerate(top3):
        pin_q = urllib.parse.quote(f"{s['name']}, {dist}, Tamil Nadu")
        pin_href = f"https://www.google.com/maps/search/?api=1&query={pin_q}"
        gmap_pin_src = f"https://maps.google.com/maps?q={urllib.parse.quote(s['name']+', '+dist+', Tamil Nadu')}&z=15&output=embed"
        col = [C["accent"], C["blue"], C["orange"]][i]
        station_pins.append(html.Div([
            html.Div(style={"display":"flex","alignItems":"center","gap":"8px","marginBottom":"4px"},children=[
                html.Span(f"#{i+1}",style={"fontFamily":"monospace","fontSize":"11px","fontWeight":"700","color":col,"background":col+"22","padding":"2px 6px","borderRadius":"4px"}),
                html.Span(s["name"],style={"fontSize":"12px","fontWeight":"600","color":C["text"]}),
            ]),
            html.Div(style={"display":"flex","gap":"6px"},children=[
                html.A("📍 View on Maps",href=pin_href,target="_blank",
                    style={"fontSize":"10px","color":col,"textDecoration":"none",
                           "padding":"3px 8px","borderRadius":"10px",
                           "background":col+"15","border":f"1px solid {col}44"}),
                html.A("🔍 Street View",
                    href=f"https://www.google.com/maps/@{s['lat']},{s['lon']},3a,75y,90t/data=!3m1!1e3",
                    target="_blank",
                    style={"fontSize":"10px","color":C["muted"],"textDecoration":"none",
                           "padding":"3px 8px","borderRadius":"10px",
                           "background":"rgba(255,255,255,0.06)","border":f"1px solid {C['border']}"}),
            ]),
        ],style={"padding":"10px","background":"rgba(255,255,255,0.03)","borderRadius":"8px",
                 "border":f"1px solid {C['border']}","marginBottom":"8px"}))

    res=html.Div([
        # Gauges row
        html.Div(style={"display":"grid","gridTemplateColumns":"1fr 1fr","gap":"12px"},children=[
            dcc.Graph(figure=fig_g,config={"displayModeBar":False}),
            dcc.Graph(figure=fig_r,config={"displayModeBar":False}),
        ]),
        # Stats row
        html.Div(style={"display":"grid","gridTemplateColumns":"repeat(4,1fr)","gap":"10px","marginTop":"12px"},children=[
            html.Div([html.Div(f"{r['evs']:,}",style={"fontSize":"18px","fontWeight":"700","color":C["accent"]}),html.Div("EVs registered",style={"fontSize":"9px","color":C["muted"],"textTransform":"uppercase","fontFamily":"monospace"})],style={"background":"#0b0f1a","borderRadius":"10px","padding":"12px"}),
            html.Div([html.Div(str(int(r["connectors"])),style={"fontSize":"18px","fontWeight":"700","color":C["blue"]}),html.Div("Connectors",style={"fontSize":"9px","color":C["muted"],"textTransform":"uppercase","fontFamily":"monospace"})],style={"background":"#0b0f1a","borderRadius":"10px","padding":"12px"}),
            html.Div([html.Div(f"1:{ratio:.0f}",style={"fontSize":"18px","fontWeight":"700","color":C["orange"]}),html.Div("EV:Charger ratio",style={"fontSize":"9px","color":C["muted"],"textTransform":"uppercase","fontFamily":"monospace"})],style={"background":"#0b0f1a","borderRadius":"10px","padding":"12px"}),
            html.Div([html.Div(f"{deficit:,}",style={"fontSize":"18px","fontWeight":"700","color":pcol}),html.Div("Connectors needed",style={"fontSize":"9px","color":C["muted"],"textTransform":"uppercase","fontFamily":"monospace"})],style={"background":"#0b0f1a","borderRadius":"10px","padding":"12px"}),
        ]),
        # Priority banner
        html.Div(style={"marginTop":"12px","background":"rgba(0,229,176,0.06)","border":"1px solid rgba(0,229,176,0.18)","borderRadius":"10px","padding":"12px 16px","display":"flex","gap":"12px","alignItems":"center"},children=[
            html.Span("⚡",style={"fontSize":"20px"}),
            html.Div([
                html.Div(f"Priority: {plab} — {dist} District",style={"fontWeight":"700","color":pcol,"marginBottom":"2px"}),
                html.Div(f"CLPS {clps:.3f} · {deficit} new connectors needed · EV:Charger ratio 1:{ratio:.0f}",style={"fontSize":"12px","color":C["muted"]}),
            ]),
        ]),
        # MAPS SECTION
        html.Div(style={"marginTop":"16px","display":"grid","gridTemplateColumns":"1fr 1fr","gap":"14px"},children=[
            # Left: District Google Map
            html.Div([
                html.Div(f"🗺 {dist} — Live Google Map",
                         style={"fontSize":"13px","fontWeight":"700","marginBottom":"8px","color":C["text"]}),
                html.Iframe(
                    src=gmap_src,
                    style={"width":"100%","height":"320px","border":"none","borderRadius":"10px"}
                ),
                html.A(f"🔗 Open {dist} in Google Maps →",
                       href=f"https://www.google.com/maps/search/?api=1&query={dist_q}",
                       target="_blank",
                       style={"display":"block","marginTop":"8px","fontSize":"11px",
                              "color":C["blue"],"textDecoration":"none","textAlign":"center"}),
            ],style={"background":"rgba(255,255,255,0.03)","borderRadius":"12px",
                     "border":f"1px solid {C['border']}","padding":"14px"}),
            # Right: Suggested station locations
            html.Div([
                html.Div("📍 Suggested New Charging Station Locations",
                         style={"fontSize":"13px","fontWeight":"700","marginBottom":"4px","color":C["text"]}),
                html.Div(f"Top 3 recommended sites in {dist} — click to open in Google Maps",
                         style={"fontSize":"10px","color":C["muted"],"marginBottom":"12px"}),
                *station_pins,
                html.Div(style={"marginTop":"8px","padding":"8px 10px","background":"rgba(61,142,255,0.06)","borderRadius":"8px","border":"1px solid rgba(61,142,255,0.15)"},children=[
                    html.Div("💡 Selection criteria: high EV traffic zones, existing transport hubs, NH corridors & industrial estates with grid connectivity.",
                             style={"fontSize":"10px","color":C["muted"],"lineHeight":"1.5"}),
                ]),
            ],style={"background":"rgba(255,255,255,0.03)","borderRadius":"12px",
                     "border":f"1px solid {C['border']}","padding":"14px"}),
        ]),
    ])
    return res, f"{we}%", f"{wi}%", f"{wt}%"

if __name__=="__main__":
    app.run(debug=True,port=8050)
