# Each sequence is made separately. These location and continuity cues travel with the copied prompt.
places = {
'OP':[
'Late-September sunset. The red-brick alley opens onto a shuttered shopping street on the right.',
'Old arcade seen from behind the players. Two round stools, one dented red button on the left, copper tokens.',
'A flashback. Gamepads at home, then the school gate and a narrow red-brick shopping alley at sunset.',
'Red brick alley at sunset. Pink-capped pen by the curb, loose homework blowing to screen right.',
'Alley opening onto the road. Green bin by the alley wall. The convenience store is across the road to the right.',
'Two costumes for the same heroine: @image1 becomes @image3. Her opponent @image2 is between her and the store on the right.',
'Underground concourse, stopped escalator and concrete pillars. Bright weapon effects reflect in the polished marble.',
'One heroine in three different costumes across three cuts. Use the same face in every outfit.',
'Underground stadium. Steam, hard arena spotlights and a silver mirror cape.',
'Crowded underground arena seen from the front row. A steel rail cuts across the spectator’s view.',
'Slip from the arena into an imagined arcade reflected in copper. Seen from behind the players, the empty stool is on the right.',
'Imagined amber-lit arcade. The girl in white still floats a handspan above the floor.',
'Palace ballroom. Keep the black-and-white diamond pattern fixed to the floor as the camera moves.',
'The same shattered stone arena throughout. Clear the path from left to right as one coordinated team.',
'Rooftops seen from the arena. Cut from the physical world to an imagined challenge.',
'Warm arcade, seen from behind the players. Lin left, Cheng right. Copper coin, two stools, one sticky red button.'],
'BGM01':[
'Storm outside the gold shell, dusty dry air within. Lin has bare hands. Su wears blue and white, glasses on, hands free.',
'Inside the sealed city, dry amber air beside a perfectly smooth gold wall. Su wears glasses and a blue-white uniform. Bare hands.',
'Red horizontal marks connect distinct memories. At the amber wall Lin has bare hands.',
'Dry underground vault. Suits cast short shadows. Lin has bare hands. The rusted antique is a unique seven-chamber revolver.',
'Cold vault. A graphic sepia visualization of two erased events, then return to the same stone plinth.',
'Cold vault. Keep the balance as a memory. Su wears thin glasses and her blue-white uniform. Lin has bare hands.',
'Ruined slope sealed inside the dome. No rain reaches the ground. Lin carries the rusted antique low. Su keeps her glasses.',
'Below the dry hilltop, golden dome at screen right. Dust, amber light. Defenders face downhill.',
'Dry crest facing right. Su has thin glasses and blue-white sleeves. Lin has bare hands, her seven-chamber antique pointed at empty air.',
'Dry hilltop. Gold wall to the right. Lin holds the rusty antique with bare hands. Su wears blue and white, glasses on.',
'Dry stone crest, suspended dust. Lin has bare hands. The clear ruler alone is the target, with only empty air beyond it.',
'Five distinct fragments of memory in rapid succession. Each location appears alone. Only the light connects the cuts.',
'Extreme slow motion on a dry ridge. Bare right hand, cracked black grip, corroded seven-chamber revolver. A transparent ruler is the only target.',
'Absolute transition from amber confinement into blue rain. Lin wears a pink skirt and has bare hands. Wang has a torn pale-gray sleeve.',
'Cold blue rain and a small golden shell embedded in the ruined south entrance of the subway. Left fist, injured right palm.',
'Two faraway simultaneous events linked by a gold reflection in the rain.',
'Wet street, broken brick wall. Warm yellow light spills from a modest martial arts gym.',
'Blue rain after the gold shell is gone. Su in a blue-white uniform keeps her glasses on. Lin wears no gloves.'],
'ED1':[
'Small timber ramen shop, wooden counter, scallop-edged blue fish on a cream bowl. Afternoon.',
'After the match under a broken circular roof. Both of Lin’s gauntlets are gone. September sun.',
'Old timber ramen shop. Long window table, cream bowl, blue fish motif. Friends have left all weapons outside.',
'At the same long window table, lantern light and warm steam. Casual dinner, hands free of weapons.',
'Small ramen shop. Cream bowl with a tiny blue fish. A clean, weapon-free dinner scene.',
'Lantern-lit window table. Cream bowl with one tiny blue fish. The friends carry chopsticks and forks only.',
'At dusk outside the timber shop. Lanterns, navy jacket, two friends heading down the same street. No battle gear.',
'Continue along the same narrow stone street toward one crossing. Mint-colored pedestrian railings, red light. Hands free.'],
'ED2':[
'After the match. Three empty tiers of blue seats, torn roof, long diagonal sunbeam. Lin is barehanded.',
'Same empty arena. September sunlight enters from upper right. Lin’s gauntlets are gone.',
'After the match in the sunlit arena. Bare hands. The left sleeve of the white dress has a faint dust mark.',
'View from behind the arcade screen toward the players, reverse of the opening theme. One paired cabinet and two round stools.',
'September train ride toward the old neighborhood, then the walk from the platform. Hands free, navy track jacket.',
'Old timber noodle shop at dusk, paper lanterns and one chair left open. Quiet dinner, no battle equipment.',
'Old stone alley, warm lanterns ahead on the right. Preserve the direction of travel. No weapons.',
'Old shopping street, running toward the right. Long blue shadows and a row of glowing amber lanterns.',
'Old wooden ramen shop, window table, paper lanterns. A small empty chair remains on the left. Everyone is off duty.',
'Ramen shop at dusk. Amber lanterns frame the doorway. The chair at the left of the window table is still empty.']
}
posts = {
'OP':{1:'00:08.8 对上口白的起音。书包离手后，肩带向右擦过镜头。',2:'00:31–00:34 右侧可后期加书名。卡住的红键仍在左端，空凳在画面右侧。',5:'屈膝礼是插入的预告动作。切回交锋时把莉莉留在高处，下一秒才落下。',6:'01:25.4 左右给门铃留整拍。@image1、@image3 是同一人换装，画面里只有林燃和莉莉。',8:'三套衣装按切点更换。落灰时别让右手提前出现终章的旧疤。',11:'街机厅是她的想象。这里不让第一名回答，也不让她落地。',12:'02:49.8 前后跟着「遊ぼう」拉开景别，铜币滚动方向保持向右。',16:'03:39 口白响起时伸出一根手指。两人都在，书包已落在地上。'},
'ED1':{1:'记住碗底的小蓝鱼，到喝完最后一口时再看清它。',2:'00:26.8 左右才让麻雀起飞。给严肃表情留一个呼吸。',5:'先竖一根手指，唱出「二倍」时才伸第二根。',7:'片头是拳，片尾是挥手。张掌时旧疤在右手。',8:'最后留 0.60 秒余量，只在画面尾部裁。笑声和过街对白沿用原声。'},
'ED2':{3:'白裙女孩学挥手属于片尾演绎。手套已经消失，旧疤横过林燃的右掌。',4:'反打 OP 的街机厅。机位到屏幕另一侧，空凳因此移到画面左侧。柠檬水接住的瞬间匹配剪辑。',6:'让热茶从镜头外滑进来。左侧的空椅一直留到最后。',7:'听到喊名字才前倾，唱到「走り出してる」的那一刻迈步。',10:'03:15 左右「ただいま」留给落座。最后 0.12 秒只裁画面。'}
}
# Start, end, Chinese plate, optional Japanese plate.
plates=[
 (19,22,'Lv.71 ＜ Lv.90',''),
 (27,30,'等级是假的，\n是尺子。','レベルなんて嘘。\nただの物差しだ。'),
 (30,33,'Lv.75',''),(33,35,'Lv.27',''),(35,38,'Lv.1.98',''),
 (52,55,'此枪可字面意义上杀死任何存在。','この銃は文字どおり、あらゆる存在を殺せる。'),
 (58,61,'第三十区','第30区'),(69,72,'我来。','私がやる。'),(75,77,'0  ∶  0',''),
 (87,90,'O₂   15.4%',''),(90,93,'Lv.1.99     T−00:30',''),
 (147,149,'Lv.90     Lv.     Lv.1.99',''),(149,154,'Lv.',''),
 (161,163,'Lv.27',''),(176,180,'Lv.',''),(185,186.5,'Lv.',''),(222,224.4,'Lv.27',''),
 (254.2,256.8,'嗯。听见了。','うん、聞こえた。')
]
