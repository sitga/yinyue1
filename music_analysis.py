# -*- coding: utf-8 -*-
"""
在线音乐平台用户听歌数据分析
功能：数据生成、数据清洗、统计分析、可视化展示
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib
from datetime import datetime, timedelta
import random
import warnings

warnings.filterwarnings('ignore', category=UserWarning, message='.*Glyph.*missing from.*')

plt.rcParams['font.sans-serif'] = ['Microsoft YaHei', 'SimHei', 'KaiTi', 'FangSong']
plt.rcParams['font.family'] = 'sans-serif'
plt.rcParams['axes.unicode_minus'] = False

SONG_POOL = [
    (1, '晴天', '周杰伦', '流行', 269),
    (2, '七里香', '周杰伦', '流行', 299),
    (3, '稻香', '周杰伦', '流行', 223),
    (4, '告白气球', '周杰伦', '流行', 215),
    (5, '夜曲', '周杰伦', '流行', 226),
    (6, '光年之外', '邓紫棋', '流行', 235),
    (7, '泡沫', '邓紫棋', '流行', 251),
    (8, '演员', '薛之谦', '流行', 280),
    (9, '丑八怪', '薛之谦', '流行', 315),
    (10, '起风了', '买辣椒也用券', '流行', 325),
    (11, '海阔天空', 'Beyond', '摇滚', 326),
    (12, '光辉岁月', 'Beyond', '摇滚', 304),
    (13, '真的爱你', 'Beyond', '摇滚', 284),
    (14, '怒放的生命', '汪峰', '摇滚', 276),
    (15, '春天里', '汪峰', '摇滚', 312),
    (16, '梦回唐朝', '唐朝乐队', '摇滚', 412),
    (17, '无地自容', '黑豹乐队', '摇滚', 345),
    (18, '成都', '赵雷', '民谣', 325),
    (19, '南方姑娘', '赵雷', '民谣', 298),
    (20, '理想三旬', '陈鸿宇', '民谣', 286),
    (21, '董小姐', '宋冬野', '民谣', 312),
    (22, '安和桥', '宋冬野', '民谣', 334),
    (23, '斑马斑马', '宋冬野', '民谣', 276),
    (24, '天空之城', '李志', '民谣', 298),
    (25, '月光奏鸣曲', '贝多芬', '古典', 360),
    (26, '致爱丽丝', '贝多芬', '古典', 180),
    (27, '土耳其进行曲', '莫扎特', '古典', 210),
    (28, '卡农', '帕赫贝尔', '古典', 300),
    (29, '蓝色多瑙河', '施特劳斯', '古典', 420),
    (30, '命运交响曲', '贝多芬', '古典', 480),
    (31, 'Faded', 'Alan Walker', '电子', 212),
    (32, 'The Spectre', 'Alan Walker', '电子', 193),
    (33, 'Alone', 'Marshmello', '电子', 201),
    (34, 'Silence', 'Marshmello', '电子', 185),
    (35, 'Unity', 'TheFatRat', '电子', 234),
    (36, 'Time', 'Hans Zimmer', '电子', 287),
    (37, '龙拳', '周杰伦', '说唱', 234),
    (38, '双截棍', '周杰伦', '说唱', 219),
    (39, '以父之名', '周杰伦', '说唱', 342),
    (40, '我的滑板鞋', '庞麦郎', '说唱', 245),
    (41, '野子', '苏运莹', '流行', 267),
    (42, '小幸运', '田馥甄', '流行', 289),
    (43, '后来', '刘若英', '流行', 356),
    (44, '童话', '光良', '流行', 267),
    (45, '遇见', '孙燕姿', '流行', 234),
    (46, '倔强', '五月天', '摇滚', 287),
    (47, '突然好想你', '五月天', '摇滚', 312),
    (48, '知足', '五月天', '摇滚', 298),
    (49, '南山南', '马頔', '民谣', 345),
    (50, '理想', '赵雷', '民谣', 278),
]

USER_COUNT = 5000
RECORD_COUNT = 150000
DEVICES = ['手机', '电脑', '平板']
DEVICE_WEIGHTS = [0.65, 0.25, 0.10]


def generate_music_data():
    """
    生成模拟听歌数据
    返回：包含15万条听歌记录的DataFrame
    """
    print("正在生成15万条听歌数据...")
    
    np.random.seed(42)
    random.seed(42)
    
    end_date = datetime(2024, 12, 31, 23, 59, 59)
    start_date = end_date - timedelta(days=60)
    
    user_ids = [f'U{str(i).zfill(5)}' for i in range(1, USER_COUNT + 1)]
    
    user_activity_weights = np.random.exponential(1, USER_COUNT)
    user_activity_weights = user_activity_weights / user_activity_weights.sum()
    
    records = []
    
    for _ in range(RECORD_COUNT):
        user_id = np.random.choice(user_ids, p=user_activity_weights)
        
        song_idx = random.randint(0, len(SONG_POOL) - 1)
        song_id, song_name, artist, genre, total_duration = SONG_POOL[song_idx]
        
        random_days = random.randint(0, 59)
        hour_weights = [
            0.3, 0.2, 0.1, 0.1, 0.1, 0.2,
            0.4, 0.8, 1.2, 1.5, 1.8, 2.0,
            2.2, 2.0, 1.8, 1.6, 1.5, 1.8,
            2.5, 3.0, 2.8, 2.2, 1.5, 0.8
        ]
        random_hour = random.choices(range(24), weights=hour_weights)[0]
        random_minute = random.randint(0, 59)
        random_second = random.randint(0, 59)
        
        listen_start_time = start_date + timedelta(
            days=random_days,
            hours=random_hour,
            minutes=random_minute,
            seconds=random_second
        )
        
        complete_rate = np.random.beta(5, 2)
        if random.random() < 0.15:
            listen_duration = random.randint(5, int(total_duration * 0.3))
        else:
            listen_duration = int(total_duration * min(complete_rate, 1.0))
        
        listen_duration = max(1, listen_duration)
        
        is_complete = listen_duration >= total_duration * 0.9
        
        device = random.choices(DEVICES, weights=DEVICE_WEIGHTS)[0]
        
        records.append({
            '用户ID': user_id,
            '歌曲ID': song_id,
            '歌曲名称': song_name,
            '歌手': artist,
            '音乐类型': genre,
            '听歌开始时间': listen_start_time,
            '听歌时长(秒)': listen_duration,
            '歌曲总时长(秒)': total_duration,
            '是否完整播放': is_complete,
            '播放设备': device
        })
    
    df = pd.DataFrame(records)
    df = df.sort_values('听歌开始时间').reset_index(drop=True)
    
    if random.random() < 0.02:
        for _ in range(50):
            idx = random.randint(0, len(df) - 1)
            df.loc[idx, '听歌时长(秒)'] = np.nan
    
    if random.random() < 0.01:
        for _ in range(30):
            idx = random.randint(0, len(df) - 1)
            df.loc[idx, '播放设备'] = np.nan
    
    for _ in range(100):
        idx = random.randint(0, len(df) - 1)
        df.loc[idx, '听歌时长(秒)'] = df.loc[idx, '歌曲总时长(秒)'] + random.randint(10, 60)
    
    for _ in range(50):
        idx = random.randint(0, len(df) - 1)
        df.loc[idx, '听歌时长(秒)'] = -random.randint(1, 30)
    
    duplicate_indices = random.sample(range(len(df)), 200)
    duplicates = df.iloc[duplicate_indices].copy()
    df = pd.concat([df, duplicates], ignore_index=True)
    
    print(f"数据生成完成，共 {len(df)} 条记录")
    return df


def clean_data(df):
    """
    数据清洗：处理缺失值、异常值、重复记录
    参数：df - 原始数据DataFrame
    返回：清洗后的DataFrame
    """
    print("\n开始数据清洗...")
    original_count = len(df)
    
    print(f"原始数据量：{original_count} 条")
    
    missing_before = df.isnull().sum()
    print(f"缺失值统计：\n{missing_before[missing_before > 0]}")
    
    df_cleaned = df.dropna(subset=['听歌时长(秒)'])
    print(f"删除听歌时长缺失记录：{len(df) - len(df_cleaned)} 条")
    
    df_cleaned['播放设备'] = df_cleaned['播放设备'].fillna('未知设备')
    
    abnormal_high = df_cleaned[df_cleaned['听歌时长(秒)'] > df_cleaned['歌曲总时长(秒)']]
    print(f"听歌时长>歌曲总时长的异常记录：{len(abnormal_high)} 条")
    
    abnormal_negative = df_cleaned[df_cleaned['听歌时长(秒)'] < 0]
    print(f"听歌时长<0的异常记录：{len(abnormal_negative)} 条")
    
    df_cleaned = df_cleaned[
        (df_cleaned['听歌时长(秒)'] >= 0) & 
        (df_cleaned['听歌时长(秒)'] <= df_cleaned['歌曲总时长(秒)'])
    ]
    
    duplicates = df_cleaned.duplicated()
    duplicate_count = duplicates.sum()
    print(f"重复记录：{duplicate_count} 条")
    df_cleaned = df_cleaned.drop_duplicates()
    
    df_cleaned['是否完整播放'] = df_cleaned['听歌时长(秒)'] >= df_cleaned['歌曲总时长(秒)'] * 0.9
    
    df_cleaned = df_cleaned.sort_values('听歌开始时间').reset_index(drop=True)
    
    print(f"清洗后数据量：{len(df_cleaned)} 条")
    print(f"共删除：{original_count - len(df_cleaned)} 条记录")
    
    return df_cleaned


def analyze_data(df):
    """
    统计分析：计算各项指标
    参数：df - 清洗后的数据DataFrame
    返回：包含各项统计结果的字典
    """
    print("\n开始统计分析...")
    
    results = {}
    
    df['日期'] = df['听歌开始时间'].dt.date
    df['小时'] = df['听歌开始时间'].dt.hour
    df['星期'] = df['听歌开始时间'].dt.dayofweek
    df['月份'] = df['听歌开始时间'].dt.to_period('M')
    
    print("计算每日听歌趋势...")
    daily_stats = df.groupby('日期').agg({
        '用户ID': 'count',
        '听歌时长(秒)': 'sum'
    }).reset_index()
    daily_stats.columns = ['日期', '听歌人次', '总听歌时长(秒)']
    results['每日统计'] = daily_stats
    
    print("计算每小时听歌趋势...")
    hourly_stats = df.groupby('小时').agg({
        '用户ID': 'count',
        '听歌时长(秒)': 'sum'
    }).reset_index()
    hourly_stats.columns = ['小时', '听歌人次', '总听歌时长(秒)']
    results['每小时统计'] = hourly_stats
    
    print("分析音乐类型...")
    genre_stats = df.groupby('音乐类型').agg({
        '用户ID': 'count',
        '是否完整播放': 'mean'
    }).reset_index()
    genre_stats.columns = ['音乐类型', '播放量', '完整播放率']
    genre_stats['播放量占比'] = genre_stats['播放量'] / genre_stats['播放量'].sum() * 100
    genre_stats['完整播放率'] = genre_stats['完整播放率'] * 100
    results['音乐类型统计'] = genre_stats
    
    print("计算歌曲热度排行...")
    song_stats = df.groupby(['歌曲ID', '歌曲名称', '歌手']).agg({
        '用户ID': 'count',
        '听歌时长(秒)': 'sum',
        '是否完整播放': 'mean'
    }).reset_index()
    song_stats.columns = ['歌曲ID', '歌曲名称', '歌手', '播放量', '总听歌时长(秒)', '完整播放率']
    song_stats['完整播放率'] = song_stats['完整播放率'] * 100
    song_top10 = song_stats.sort_values('播放量', ascending=False).head(10)
    results['歌曲热度Top10'] = song_top10
    
    print("计算歌手热度排行...")
    artist_stats = df.groupby('歌手').agg({
        '用户ID': 'count',
        '听歌时长(秒)': 'sum',
        '是否完整播放': 'mean'
    }).reset_index()
    artist_stats.columns = ['歌手', '播放量', '总听歌时长(秒)', '完整播放率']
    artist_stats['完整播放率'] = artist_stats['完整播放率'] * 100
    artist_top10 = artist_stats.sort_values('播放量', ascending=False).head(10)
    results['歌手热度Top10'] = artist_top10
    
    print("分析播放设备...")
    device_stats = df.groupby('播放设备').agg({
        '用户ID': 'count'
    }).reset_index()
    device_stats.columns = ['播放设备', '用户数']
    device_stats['占比'] = device_stats['用户数'] / device_stats['用户数'].sum() * 100
    results['播放设备统计'] = device_stats
    
    print("计算用户活跃度分层...")
    recent_30_days = df['听歌开始时间'].max() - timedelta(days=30)
    df_recent = df[df['听歌开始时间'] >= recent_30_days]
    
    user_activity = df_recent.groupby('用户ID')['日期'].nunique().reset_index()
    user_activity.columns = ['用户ID', '活跃天数']
    
    def classify_activity(days):
        if days >= 20:
            return '高活跃'
        elif days >= 10:
            return '中活跃'
        else:
            return '低活跃'
    
    user_activity['活跃等级'] = user_activity['活跃天数'].apply(classify_activity)
    activity_dist = user_activity.groupby('活跃等级')['用户ID'].count().reset_index()
    activity_dist.columns = ['活跃等级', '用户数']
    activity_dist['占比'] = activity_dist['用户数'] / activity_dist['用户数'].sum() * 100
    results['用户活跃度分层'] = activity_dist
    
    print("计算周-时段热力图数据...")
    heatmap_data = df.groupby(['星期', '小时']).size().unstack(fill_value=0)
    results['热力图数据'] = heatmap_data
    
    print("计算月度音乐类型播放量...")
    monthly_genre = df.groupby(['月份', '音乐类型']).size().unstack(fill_value=0)
    results['月度音乐类型统计'] = monthly_genre
    
    print("统计分析完成！")
    return results


def create_visualizations(results, output_dir='./'):
    """
    可视化展示：生成各类图表
    参数：results - 统计分析结果字典
    参数：output_dir - 图片输出目录
    """
    print("\n开始生成可视化图表...")
    
    plt.style.use('seaborn-v0_8-whitegrid')
    colors = ['#FF6B6B', '#4ECDC4', '#45B7D1', '#96CEB4', '#FFEAA7', '#DDA0DD']
    
    print("生成热力图：一周7天×24小时听歌人次...")
    fig, ax = plt.subplots(figsize=(16, 8))
    heatmap_data = results['热力图数据']
    
    im = ax.imshow(heatmap_data.values, cmap='YlOrRd', aspect='auto')
    
    ax.set_xticks(range(24))
    ax.set_xticklabels([f'{h}:00' for h in range(24)], rotation=45, ha='right')
    ax.set_yticks(range(7))
    ax.set_yticklabels(['周一', '周二', '周三', '周四', '周五', '周六', '周日'])
    
    ax.set_xlabel('时段', fontsize=12)
    ax.set_ylabel('星期', fontsize=12)
    ax.set_title('一周听歌时段热力图（人次分布）', fontsize=14, fontweight='bold')
    
    cbar = plt.colorbar(im, ax=ax)
    cbar.set_label('听歌人次', fontsize=11)
    
    for i in range(7):
        for j in range(24):
            text = ax.text(j, i, heatmap_data.values[i, j],
                          ha='center', va='center', color='black', fontsize=7)
    
    plt.tight_layout()
    plt.savefig(f'{output_dir}heatmap_weekly_hourly.png', dpi=300, bbox_inches='tight')
    plt.close()
    print("热力图已保存：heatmap_weekly_hourly.png")
    
    print("生成堆叠柱状图：月度音乐类型播放量...")
    fig, ax = plt.subplots(figsize=(12, 7))
    monthly_genre = results['月度音乐类型统计']
    
    monthly_genre.plot(kind='bar', stacked=True, ax=ax, color=colors[:len(monthly_genre.columns)])
    
    ax.set_xlabel('月份', fontsize=12)
    ax.set_ylabel('播放量', fontsize=12)
    ax.set_title('不同音乐类型的月度播放量', fontsize=14, fontweight='bold')
    ax.legend(title='音乐类型', bbox_to_anchor=(1.02, 1), loc='upper left')
    
    xticks = [str(period) for period in monthly_genre.index]
    ax.set_xticklabels(xticks, rotation=0)
    
    plt.tight_layout()
    plt.savefig(f'{output_dir}bar_monthly_genre.png', dpi=300, bbox_inches='tight')
    plt.close()
    print("堆叠柱状图已保存：bar_monthly_genre.png")
    
    print("生成水平柱状图：歌曲热度Top10...")
    fig, ax = plt.subplots(figsize=(12, 8))
    song_top10 = results['歌曲热度Top10'].sort_values('播放量', ascending=True)
    
    bars = ax.barh(song_top10['歌曲名称'], song_top10['播放量'], color='#4ECDC4')
    
    for bar, (idx, row) in zip(bars, song_top10.iterrows()):
        ax.text(bar.get_width() + 50, bar.get_y() + bar.get_height()/2,
               f'{row["歌手"]} ({int(row["播放量"])})',
               va='center', fontsize=9)
    
    ax.set_xlabel('播放量', fontsize=12)
    ax.set_ylabel('歌曲名称', fontsize=12)
    ax.set_title('歌曲热度Top10（按播放量）', fontsize=14, fontweight='bold')
    
    plt.tight_layout()
    plt.savefig(f'{output_dir}bar_song_top10.png', dpi=300, bbox_inches='tight')
    plt.close()
    print("歌曲热度柱状图已保存：bar_song_top10.png")
    
    print("生成水平柱状图：歌手热度Top10...")
    fig, ax = plt.subplots(figsize=(12, 8))
    artist_top10 = results['歌手热度Top10'].sort_values('播放量', ascending=True)
    
    bars = ax.barh(artist_top10['歌手'], artist_top10['播放量'], color='#FF6B6B')
    
    for bar, (idx, row) in zip(bars, artist_top10.iterrows()):
        ax.text(bar.get_width() + 50, bar.get_y() + bar.get_height()/2,
               f'{int(row["播放量"])}次',
               va='center', fontsize=9)
    
    ax.set_xlabel('播放量', fontsize=12)
    ax.set_ylabel('歌手', fontsize=12)
    ax.set_title('歌手热度Top10（按播放量）', fontsize=14, fontweight='bold')
    
    plt.tight_layout()
    plt.savefig(f'{output_dir}bar_artist_top10.png', dpi=300, bbox_inches='tight')
    plt.close()
    print("歌手热度柱状图已保存：bar_artist_top10.png")
    
    print("生成饼图：音乐类型播放量占比...")
    fig, ax = plt.subplots(figsize=(10, 10))
    genre_stats = results['音乐类型统计']
    
    wedges, texts, autotexts = ax.pie(
        genre_stats['播放量'],
        labels=genre_stats['音乐类型'],
        autopct='%1.1f%%',
        colors=colors[:len(genre_stats)],
        explode=[0.02] * len(genre_stats),
        shadow=True,
        startangle=90
    )
    
    for autotext in autotexts:
        autotext.set_fontsize(11)
        autotext.set_fontweight('bold')
    
    ax.set_title('音乐类型播放量占比', fontsize=14, fontweight='bold')
    
    plt.tight_layout()
    plt.savefig(f'{output_dir}pie_genre.png', dpi=300, bbox_inches='tight')
    plt.close()
    print("音乐类型饼图已保存：pie_genre.png")
    
    print("生成饼图：播放设备占比...")
    fig, ax = plt.subplots(figsize=(10, 10))
    device_stats = results['播放设备统计']
    
    device_colors = ['#45B7D1', '#96CEB4', '#FFEAA7', '#DDA0DD']
    
    wedges, texts, autotexts = ax.pie(
        device_stats['用户数'],
        labels=device_stats['播放设备'],
        autopct='%1.1f%%',
        colors=device_colors[:len(device_stats)],
        explode=[0.02] * len(device_stats),
        shadow=True,
        startangle=90
    )
    
    for autotext in autotexts:
        autotext.set_fontsize(11)
        autotext.set_fontweight('bold')
    
    ax.set_title('播放设备占比', fontsize=14, fontweight='bold')
    
    plt.tight_layout()
    plt.savefig(f'{output_dir}pie_device.png', dpi=300, bbox_inches='tight')
    plt.close()
    print("播放设备饼图已保存：pie_device.png")
    
    print("\n所有可视化图表生成完成！")


def print_summary(results):
    """
    打印分析摘要
    参数：results - 统计分析结果字典
    """
    print("\n" + "="*60)
    print("数据分析摘要报告")
    print("="*60)
    
    print("\n【音乐类型分析】")
    genre_stats = results['音乐类型统计'].sort_values('播放量', ascending=False)
    print(genre_stats.to_string(index=False))
    
    print("\n【歌曲热度Top10】")
    song_top10 = results['歌曲热度Top10'][['歌曲名称', '歌手', '播放量', '完整播放率']]
    print(song_top10.to_string(index=False))
    
    print("\n【歌手热度Top10】")
    artist_top10 = results['歌手热度Top10'][['歌手', '播放量', '完整播放率']]
    print(artist_top10.to_string(index=False))
    
    print("\n【播放设备分布】")
    device_stats = results['播放设备统计']
    print(device_stats.to_string(index=False))
    
    print("\n【用户活跃度分层】")
    activity_dist = results['用户活跃度分层']
    print(activity_dist.to_string(index=False))
    
    print("\n" + "="*60)


def main():
    """
    主函数：整合所有功能模块
    """
    print("="*60)
    print("在线音乐平台用户听歌数据分析系统")
    print("="*60)
    
    df = generate_music_data()
    
    df_cleaned = clean_data(df)
    
    results = analyze_data(df_cleaned)
    
    print_summary(results)
    
    create_visualizations(results)
    
    print("\n分析完成！生成的文件：")
    print("  - heatmap_weekly_hourly.png (热力图)")
    print("  - bar_monthly_genre.png (月度音乐类型柱状图)")
    print("  - bar_song_top10.png (歌曲热度Top10)")
    print("  - bar_artist_top10.png (歌手热度Top10)")
    print("  - pie_genre.png (音乐类型占比饼图)")
    print("  - pie_device.png (播放设备占比饼图)")


if __name__ == '__main__':
    main()
