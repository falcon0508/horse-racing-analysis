# mappings.py

laptime_column_mapping = {
    "レースID": "race_id",
    "ラップタイム1": "lap_time_1",
    "ラップタイム2": "lap_time_2",
    "ラップタイム3": "lap_time_3",
    "ラップタイム4": "lap_time_4",
    "ラップタイム5": "lap_time_5",
    "ラップタイム6": "lap_time_6",
    "ラップタイム7": "lap_time_7",
    "ラップタイム8": "lap_time_8",
    "ラップタイム9": "lap_time_9",
    "ラップタイム10": "lap_time_10",
    "ラップタイム11": "lap_time_11",
    "ラップタイム12": "lap_time_12",
    "ラップタイム13": "lap_time_13",
    "ラップタイム14": "lap_time_14",
    "ラップタイム15": "lap_time_15",
    "ラップタイム16": "lap_time_16",
    "ラップタイム17": "lap_time_17",
    "ラップタイム18": "lap_time_18",
    "ペース1": "pace_1",
    "ペース2": "pace_2",
    "ペース3": "pace_3",
    "ペース4": "pace_4",
    "ペース5": "pace_5",
    "ペース6": "pace_6",
    "ペース7": "pace_7",
    "ペース8": "pace_8",
    "ペース9": "pace_9",
    "ペース10": "pace_10",
    "ペース11": "pace_11",
    "ペース12": "pace_12",
    "ペース13": "pace_13",
    "ペース14": "pace_14",
    "ペース15": "pace_15",
    "ペース16": "pace_16",
    "ペース17": "pace_17",
    "ペース18": "pace_18",
    "前半3ハロン": "first_3f",
    "上がり3ハロン": "final_3f",
}

corner_passing_order_column_mapping = {
    "レースID": "race_id",
    "1コーナー": "corner_1_order",
    "2コーナー": "corner_2_order",
    "3コーナー": "corner_3_order",
    "4コーナー": "corner_4_order",
}

important_odds_cols = {
    "レースID": "race_id",
    "単勝1_馬番": "win_1_horse_number",
    "単勝2_馬番": "win_2_horse_number",
    "単勝1_オッズ": "win_1_odds",
    "単勝2_オッズ": "win_2_odds",
    "単勝1_人気": "win_1_popularity",
    "単勝2_人気": "win_2_popularity",
}

important_race_result_cols = {
    "レース馬番ID": "race_horse_id",
    "レースID": "race_id",
    "レース日付": "race_date",
    "競馬場名": "racecourse_name",
    "レース名": "race_name",
    "芝・ダート区分": "surface_type",
    "距離(m)": "distance_m",
    "天候": "weather",
    "馬場状態1": "track_condition_1",
    "着順": "finish_position",
    "枠番": "frame_number",
    "馬番": "horse_number",
    "馬名": "horse_name",
    "性別": "sex",
    "馬齢": "horse_age",
    "斤量": "carried_weight",
    "騎手": "jockey",
    "タイム": "race_time",
    "着差": "margin",
    "1コーナー": "corner_1_position",
    "2コーナー": "corner_2_position",
    "3コーナー": "corner_3_position",
    "4コーナー": "corner_4_position",
    "上り": "final_section_time",
    "単勝": "win_odds",
    "人気": "popularity",
    "馬体重": "horse_weight",
    "場体重増減": "horse_weight_change",
    "調教師": "trainer",
    "賞金(万円)": "prize_money_10k_yen",
}

sex_mapping = {
    "牡": "male",
    "牝": "female",
    "セ": "gelding",
}

surface_mapping = {
    "芝": "turf",
    "ダート": "dirt",
    "障害": "obstacle",
}

racecourse_mapping = {
    "札幌": "Sapporo",
    "函館": "Hakodate",
    "福島": "Fukushima",
    "新潟": "Niigata",
    "東京": "Tokyo",
    "中山": "Nakayama",
    "中京": "Chukyo",
    "京都": "Kyoto",
    "阪神": "Hanshin",
    "小倉": "Kokura",
}

weather_mapping = {
    "晴": "sunny",
    "曇": "cloudy",
    "雨": "rain",
    "小雨": "light_rain",
    "雪": "snow",
    "小雪": "light_snow",
}

track_condition_mapping = {
    "良": "firm",
    "稍重": "good",
    "重": "yielding",
    "不良": "soft",
}