# Frame-by-frame classification, every 2 s, by eye from frame sheets (3 Dec 2026). Sponsor reads excluded.
# shot: DOC page/document, PER person/portrait (incl. host, interview), PLC place, MAP, DAT data/chart,
#       TXT quote/text, MEC mechanism/diagram/simulation, OBJ object, FTM footage-modern, FTA footage/photo archival, CRD title/turn card
# ground: MAP flat/period map, SAT satellite/3D terrain, FTG footage (the shot's own live picture), PHO place/period photo,
#       BLR blurred/toned copy of own photo, COL collage of real sources, ART art/illustration scene, PAPER paper desk / paper sheet,
#       PAGE the page or screen itself fills the frame, GRID flat colour field with grid/pattern, FLAT flat colour plain, BLK black/near-black panel
VIDEOS = {
 'VX':  ('Vox', 'History Can\'t Hide: Latino ICE agents (X9hUgEy__ZE)'),
 'JHn': ('Johnny Harris', 'nukes (sound-study sheet "nukes", cold open 0-148 s)'),
 'JHs': ('Johnny Harris', 'Switzerland (sound-study sheet "swiss", 650-704 s)'),
 'JHo': ('Johnny Harris', 'ocean / fishing fleets (sound-study sheet "ocean", 840-894 s)'),
 'PM1': ('PolyMatter', 'How College Broke the Labor Market (ITwNiZ_j_24)'),
 'PM2': ('PolyMatter', 'Why the Average New Car Costs $50,000 (QEVTeJtzJFo)'),
 'SP1': ('Search Party', 'Why no one wants to host the Olympics (VpMgn0S3QOE)'),
 'SP2': ('Search Party', 'The surreal power of Serbian football fans (tQq1UN0x9ao)'),
 'PE1': ('Phil Edwards', 'The secret economics of Google Street View (Jp2Qgw44MsA)'),
 'PE2': ('Phil Edwards', 'Why the 90s looked like that (kV42fuPGaXk)'),
 'HT1': ('Howtown', 'What the actual science says about "brain rot" (tdIUMkXxtHg)'),
 'HT2': ('Howtown', 'Why horses lost their toes (uGabaaJ2r7k)'),
}
ROWS = []
def R(v, ts, shot, ground, acc):
    if isinstance(ts, tuple): ts = list(range(ts[0], ts[1] + 1, 2))
    if isinstance(ts, int): ts = [ts]
    for t in ts: ROWS.append((v, t, shot, ground, acc))
Y, N = 1, 0
# ---- PolyMatter
R('PM1',(2,8),'DAT','FTG',Y); R('PM1',(10,24),'DAT','FTG',Y); R('PM1',(26,32),'DAT','FTG',N); R('PM1',(34,44),'PLC','FTG',N)
R('PM1',(46,64),'DAT','GRID',Y); R('PM1',66,'MAP','SAT',N); R('PM1',(68,80),'MAP','SAT',Y); R('PM1',(82,88),'FTM','FTG',N)
R('PM1',(960,964),'DAT','GRID',Y); R('PM1',(966,972),'PLC','FTG',N); R('PM1',(974,978),'DOC','FTG',N); R('PM1',(980,982),'DOC','PAGE',N)
R('PM1',(984,990),'PLC','FTG',N); R('PM1',(992,1000),'PLC','FTG',N); R('PM1',(1002,1004),'FTM','FTG',N)
R('PM2',(2,16),'DAT','FTG',N); R('PM2',(18,20),'FTM','FTG',N); R('PM2',22,'FTM','FTG',Y); R('PM2',(24,32),'PLC','FTG',N)
R('PM2',(34,36),'FTM','FTG',Y); R('PM2',(38,44),'PLC','FTG',N); R('PM2',(46,58),'FTM','FTG',N); R('PM2',(60,64),'FTM','FTG',Y)
R('PM2',(66,86),'FTM','FTG',N); R('PM2',88,'PLC','FTG',N)
R('PM2',560,'OBJ','FTG',Y); R('PM2',(562,576),'PLC','FTG',N); R('PM2',(578,580),'FTM','FTG',Y); R('PM2',(582,584),'PLC','FTG',N)
R('PM2',(586,588),'FTM','FTG',N); R('PM2',(590,594),'PLC','FTG',Y); R('PM2',(596,598),'PLC','FTG',N); R('PM2',(600,604),'FTM','FTG',N)
# ---- Search Party
R('SP1',0,'FTA','FTG',Y); R('SP1',2,'FTA','FTG',N); R('SP1',(4,6),'PER','FTG',Y); R('SP1',8,'CRD','FTG',N); R('SP1',10,'FTM','FTG',N)
R('SP1',12,'FTM','FTG',Y); R('SP1',(14,18),'FTM','FTG',N); R('SP1',(20,22),'PER','FTG',N); R('SP1',(24,26),'FTM','FTG',N)
R('SP1',28,'FTM','FTG',Y); R('SP1',(30,34),'FTA','FTG',Y); R('SP1',36,'FTA','FTG',N); R('SP1',38,'MAP','MAP',N); R('SP1',(40,58),'MAP','MAP',Y)
R('SP1',(60,70),'FTM','FTG',N); R('SP1',(72,82),'PER','FTG',N); R('SP1',84,'FTA','FTG',N); R('SP1',86,'FTM','FTG',N); R('SP1',88,'FTM','FTG',Y)
R('SP1',(448,450),'DAT','BLK',Y); R('SP1',(452,454),'DOC','PAGE',N); R('SP1',(456,466),'PER','FTG',N); R('SP1',(468,470),'PLC','FTG',Y)
R('SP1',(472,480),'FTM','FTG',Y); R('SP1',(482,484),'PLC','FTG',N); R('SP1',486,'MAP','MAP',N); R('SP1',(488,490),'MAP','MAP',Y); R('SP1',492,'MAP','MAP',N)
R('SP2',0,'DOC','PAGE',N); R('SP2',2,'PER','FTG',Y); R('SP2',4,'DOC','PAGE',Y); R('SP2',6,'TXT','PAGE',Y); R('SP2',(8,20),'FTM','FTG',Y)
R('SP2',22,'FTM','FTG',N); R('SP2',(24,28),'FTM','FTG',Y); R('SP2',(30,32),'PER','FTG',Y); R('SP2',(34,36),'FTM','FTG',Y); R('SP2',38,'PER','FTG',N)
R('SP2',(40,42),'PER','FTG',Y); R('SP2',(44,48),'FTM','FTG',N); R('SP2',50,'PLC','FTG',N); R('SP2',(52,60),'PER','FTG',Y); R('SP2',62,'FTM','FTG',N)
R('SP2',(64,68),'PLC','FTG',N); R('SP2',(70,72),'PER','FTG',Y); R('SP2',74,'FTM','FTG',Y); R('SP2',76,'PER','FTG',Y); R('SP2',(78,82),'FTM','FTG',N); R('SP2',(84,88),'PER','FTG',N)
R('SP2',(1029,1033),'PER','FTG',Y); R('SP2',(1035,1039),'FTM','FTG',N); R('SP2',1041,'PER','FTG',N); R('SP2',(1043,1045),'FTM','FTG',N)
R('SP2',(1047,1055),'DAT','GRID',Y); R('SP2',(1057,1073),'TXT','BLK',Y)
# ---- Phil Edwards
R('PE1',[0,4,10,12,14,20,24,42,48,50,52,58,64,70,88],'OBJ','PAPER',N)   # real tablet in hand on the real tabletop (demo desk)
R('PE1',[6,8,22,44,56,72,76,82],'PER','FTG',N); R('PE1',(16,18),'FTM','FTG',Y); R('PE1',26,'OBJ','FLAT',N); R('PE1',(28,40),'MAP','MAP',Y)
R('PE1',46,'PLC','FTG',N); R('PE1',54,'PLC','FTG',N); R('PE1',(60,62),'PLC','FTG',Y); R('PE1',(66,68),'PLC','FTG',N); R('PE1',74,'PER','FTG',N)
R('PE1',78,'CRD','BLK',N); R('PE1',80,'CRD','BLK',Y); R('PE1',(84,86),'MAP','MAP',Y)
R('PE2',496,'PER','FTG',N); R('PE2',(510,512),'DOC','PAPER',N); R('PE2',(514,520),'OBJ','BLK',Y); R('PE2',(522,528),'DOC','PAGE',N)
R('PE2',(530,532),'DOC','PAGE',Y); R('PE2',(534,538),'PER','PHO',N); R('PE2',(540,544),'TXT','PAGE',N)
R('PE2',(957,977),'FTA','FTG',N); R('PE2',(979,983),'DOC','PAPER',N); R('PE2',(985,999),'MEC','PAPER',N); R('PE2',1001,'MEC','PAPER',Y)
# ---- Howtown
R('HT1',0,'PER','FTG',N); R('HT1',(2,4),'CRD','COL',N); R('HT1',(6,10),'MEC','FLAT',N); R('HT1',12,'PER','FTG',N); R('HT1',(14,20),'OBJ','FLAT',Y)
R('HT1',(22,24),'MEC','ART',Y); R('HT1',(26,28),'PER','FTG',N); R('HT1',(30,32),'TXT','ART',Y); R('HT1',34,'OBJ','FLAT',Y); R('HT1',(36,38),'PER','FTG',N)
R('HT1',(40,48),'FTM','COL',N); R('HT1',50,'PER','FTG',N); R('HT1',(52,56),'FTM','COL',N); R('HT1',(58,60),'PER','FTG',N); R('HT1',(62,64),'DOC','PAGE',N)
R('HT1',66,'PER','FTG',N); R('HT1',(68,70),'DOC','ART',Y); R('HT1',72,'DOC','COL',Y); R('HT1',(74,76),'DOC','PAGE',Y); R('HT1',(78,84),'PER','FTG',N); R('HT1',(86,88),'DOC','PAGE',N)
R('HT2',366,'DOC','BLK',N); R('HT2',(368,370),'PLC','FTG',N); R('HT2',(372,378),'FTM','FTG',N); R('HT2',(380,394),'MEC','PAPER',N); R('HT2',396,'PER','FTG',N)
R('HT2',(398,400),'DAT','PAPER',N); R('HT2',(402,404),'FTM','FTG',N); R('HT2',406,'MEC','PAPER',N); R('HT2',408,'FTM','FTG',N); R('HT2',(410,412),'MEC','PAPER',N); R('HT2',414,'FTM','FTG',N)
R('HT2',(702,712),'OBJ','BLK',Y); R('HT2',(714,716),'PER','PAPER',N); R('HT2',(718,724),'OBJ','BLK',N); R('HT2',(726,728),'OBJ','PAPER',N); R('HT2',(730,732),'PER','PAPER',N)
R('HT2',(734,736),'OBJ','PHO',N); R('HT2',(738,742),'OBJ','COL',N); R('HT2',(744,746),'PER','PAPER',N)
# ---- Johnny Harris
R('JHn',(0,2),'FTA','BLK',N); R('JHn',(4,14),'PER','FTG',N); R('JHn',16,'MEC','FTG',Y); R('JHn',(18,28),'MEC','SAT',N); R('JHn',(30,32),'MEC','FTG',N)
R('JHn',(34,36),'MEC','SAT',N); R('JHn',(38,86),'MEC','SAT',Y); R('JHn',(88,98),'MEC','FTG',N); R('JHn',(100,104),'MEC','FTG',Y); R('JHn',(106,112),'FTA','BLK',N)
R('JHn',114,'MAP','BLK',Y); R('JHn',116,'FTA','BLK',N); R('JHn',(118,120),'FTA','BLK',Y); R('JHn',(122,124),'MEC','BLK',Y); R('JHn',126,'OBJ','BLK',Y); R('JHn',128,'FTA','BLK',N)
R('JHn',(130,132),'MEC','FTG',N); R('JHn',(134,136),'MEC','BLK',N); R('JHn',(138,144),'MEC','SAT',N); R('JHn',(146,148),'MEC','SAT',Y)
R('JHs',(650,654),'FTA','BLK',N); R('JHs',(656,660),'PER','FTG',Y); R('JHs',(662,664),'FTM','FTG',Y); R('JHs',(666,672),'MAP','SAT',Y); R('JHs',674,'PER','FTG',Y)
R('JHs',(676,680),'FTM','FTG',N); R('JHs',682,'FTM','FTG',Y); R('JHs',(684,686),'PLC','FTG',N); R('JHs',688,'MAP','SAT',Y); R('JHs',(690,692),'PER','FTG',Y)
R('JHs',694,'PLC','FTG',N); R('JHs',696,'PER','FTG',N); R('JHs',698,'PLC','FTG',N); R('JHs',700,'PLC','FTG',Y); R('JHs',702,'PLC','FTG',N); R('JHs',704,'PER','FTG',Y)
R('JHo',840,'MAP','MAP',Y); R('JHo',(842,856),'PER','FTG',N); R('JHo',(858,860),'DOC','BLK',Y); R('JHo',862,'PER','FTG',N); R('JHo',(864,874),'FTM','FTG',N)
R('JHo',876,'PER','FTG',N); R('JHo',878,'FTM','FTG',Y); R('JHo',(880,886),'FTM','FTG',N); R('JHo',(888,892),'PLC','FTG',N); R('JHo',894,'PER','FTG',N)
# ---- Vox (motion-study capture, sampled every ~2 s)
R('VX',0,'PER','FTG',N); R('VX',2,'DOC','PAPER',Y); R('VX',(4,6),'FTA','FTG',N); R('VX',(8,10),'DOC','PAPER',Y); R('VX',(12,16),'FTM','COL',N)
R('VX',(18,20),'DOC','PAPER',Y); R('VX',(22,26),'PER','FTG',Y); R('VX',(28,34),'FTM','FTG',N); R('VX',(36,40),'PER','FTG',N); R('VX',42,'DAT','PAPER',N); R('VX',44,'DAT','PAPER',Y)
R('VX',(46,52),'PER','FTG',N); R('VX',54,'CRD','FTG',Y); R('VX',(56,58),'FTM','FTG',N); R('VX',(60,64),'DAT','PAPER',Y); R('VX',(66,68),'FTM','FTG',Y); R('VX',70,'FTM','FTG',N)
R('VX',(72,76),'PER','FTG',N); R('VX',(78,80),'FTM','FTG',N); R('VX',(82,86),'PER','FTG',N); R('VX',88,'FTM','FTG',N)
R('VX',(160,162),'FTM','FTG',N); R('VX',(164,166),'PER','FTG',N); R('VX',(168,170),'PER','FTG',Y); R('VX',(172,174),'FTM','FTG',Y); R('VX',(176,184),'PER','FTG',N)
R('VX',186,'DOC','PAGE',N); R('VX',188,'DOC','PAGE',Y); R('VX',(190,196),'DAT','PAPER',N); R('VX',198,'DAT','PAPER',Y); R('VX',(200,202),'PER','FTG',Y); R('VX',206,'DAT','PAPER',N)
R('VX',266,'FTM','FTG',N); R('VX',268,'PER','FTG',N); R('VX',270,'FTM','FTG',Y); R('VX',(272,276),'PER','FTG',N); R('VX',278,'FTM','FTG',N); R('VX',280,'DAT','PAPER',N)
R('VX',(282,288),'DAT','PAPER',Y); R('VX',(290,292),'DOC','FTG',Y); R('VX',(294,296),'PER','FTG',N); R('VX',298,'FTM','FTG',Y); R('VX',(300,304),'FTM','FTG',N)
R('VX',439,'PER','FTG',N); R('VX',(441,445),'FTM','FTG',N); R('VX',(447,451),'FTM','FTG',Y); R('VX',(453,455),'PER','FTG',N); R('VX',(457,465),'DAT','PAPER',Y)
R('VX',(467,469),'PER','FTG',Y); R('VX',471,'FTM','FTG',Y); R('VX',(473,477),'PER','FTG',N)
# Talking heads (host to camera, interviews, video calls): we have no presenter, so these are reported apart.
def _rng(a,b): return list(range(a,b+1,2))
HOST = {('VX',t) for t in [0]+_rng(36,40)+_rng(46,52)+_rng(72,76)+_rng(82,86)+_rng(164,166)+_rng(176,184)+[268]+_rng(272,276)+_rng(294,296)+[439]+_rng(453,455)+_rng(473,477)}
HOST |= {('JHn',t) for t in _rng(4,14)} | {('JHs',t) for t in _rng(656,660)+[674]+_rng(690,692)+[696,704]} | {('JHo',t) for t in _rng(842,856)+[862,876,894]}
HOST |= {('SP1',t) for t in _rng(72,82)+_rng(456,466)} | {('SP2',t) for t in [2,30,32,42]+_rng(52,60)+[76]+_rng(84,88)+_rng(1029,1033)}
HOST |= {('PE1',t) for t in [6,8,22,44,56,72,74,76,82]} | {('PE2',496)}
HOST |= {('HT1',t) for t in [0,12,26,28,36,38,50,58,60,66]+_rng(78,84)} | {('HT2',t) for t in [396,714,716,730,732,744,746]}
ROWS = [(v,t,('HOST' if (v,t) in HOST else s),g,a) for (v,t,s,g,a) in ROWS]
