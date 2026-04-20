# -*- coding: utf-8 -*-
"""
在线音乐平台用户听歌数据分析
模拟近2个月的用户听歌数据，进行数据清洗、统计分析和可视化
"""
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib
from datetime import datetime, timedelta
import random
import warnings
warnings.filterwarnings('ignore')

matplotlib.rcParams['font.sans-serif'] = ['SimHei', 'Microsoft YaHei']
matplotlib.rcParams['axes.unicode_minus'] = False


def generate_music_data(n_records=150000):
    """
    生成模拟的用户听歌数据
    """
    print("=" * 60)
    print("开始生成模拟数据...")
    print(f"生成数据量: {n_records}条")
    
    music_types = ['流行', '摇滚', '古典', '民谣', '电子', '说唱']
    devices = ['手机', '电脑', '平板']
    
    artists = [
        '周杰伦', '林俊杰', '陈奕迅', '邓紫棋', '薛之谦', '许嵩', '毛不易', '华晨宇',
        '张杰', '李荣浩', 'Taylor Swift', 'Ed Sheeran', 'Adele', 'Bruno Mars',
        'Coldplay', 'Maroon 5', 'Imagine Dragons', 'The Weeknd', 'Post Malone'
    ]
    
    song_names = [
        '晴天', '七里香', '稻香', '青花瓷', '告白气球', '夜曲', '以父之名', '双截棍',
        '江南', '修炼爱情', '曹操', '不为谁而作的歌', '十年', '富士山下', '爱情转移',
        '泡沫', '光年之外', '演员', '绅士', '丑八怪', '玫瑰花的葬礼', '有何不可',
        '消愁', '像我这样的人', '烟火里的尘埃', '齐天', '这就是爱', '逆战', '模特',
        '李白', '不将就', 'Shape of You', 'Perfect', 'Hello', 'Someone Like You',
        'Uptown Funk', 'Viva La Vida', 'Sugar', 'Believer', 'Thunder', 'Blinding Lights'
    ]
    
    n_users = 5000
    n_songs = len(song_names)
    
    user_ids = [f'U{str(i).zfill(5)}' for i in range(1, n_users + 1)]
    song_ids = [f'S{str(i).zfill(4)}' for i in range(1, n_songs + 1)]
    
    song_to_artist = {}
    song_to_type = {}
    song_to_duration = {}
    
    for i, song in enumerate(song_names):
        song_id = song_ids[i]
        song_to_artist[song_id] = random.choice(artists)
        song_to_type[song_id] = random.choices(
            music_types, 
            weights=[0.35, 0.15, 0.10, 0.12, 0.15, 0.13],
            k=1
        )[0]
        song_to_duration[song_id] = random.randint(180, 360)
    
    end_date = datetime.now()
    start_date = end_date - timedelta(days=60)
    
    date_range = [start_date + timedelta(seconds=x) for x in 
                  range(0, int((end_date - start_date).total_seconds()), 3600)]
    
    hour_weights = [
        0.3, 0.2, 0.15, 0.1, 0.1, 0.15,
        0.3, 0.6, 1.0, 0.8, 0.6, 0.5,
        0.4, 0.4, 0.5, 0.7, 0.9, 1.2,
        1.5, 1.8, 1.5, 1.2, 0.8, 0.5
    ]
    
    data = []
    for _ in range(n_records):
        user_id = random.choice(user_ids)
        song_idx = random.randint(0, n_songs - 1)
        song_id = song_ids[song_idx]
        song_name = song_names[song_idx]
        artist = song_to_artist[song_id]
        music_type = song_to_type[song_id]
        total_duration = song_to_duration[song_id]
        
        base_date = random.choice(date_range)
        hour = random.choices(range(24), weights=hour_weights, k=1)[0]
        minute = random.randint(0, 59)
        listen_time = base_date.replace(hour=hour, minute=minute)
        
        if random.random() < 0.7:
            listen_duration = int(total_duration * random.uniform(0.85, 1.05))
        else:
            listen_duration = int(total_duration * random.uniform(0.1, 0.85))
        
        is_complete = 1 if listen_duration >= total_duration * 0.9 else 0
        
        device = random.choices(devices, weights=[0.6, 0.3, 0.1], k=1)[0]
        
        data.append({
            '用户ID': user_id,
            '歌曲ID': song_id,
            '歌曲名称': song_name,
            '歌手': artist,
            '音乐类型': music_type,
            '听歌开始时间': listen_time,
            '听歌时长(秒)': listen_duration,
            '歌曲总时长(秒)': total_duration,
            '是否完整播放': is_complete,
            '播放设备': device
        })
    
    df = pd.DataFrame(data)
    
    if random.random() < 0.3:
        df.loc[random.sample(range(n_records), 500), '听歌时长(秒)'] = np.nan
    if random.random() < 0.3:
        df.loc[random.sample(range(n_records), 200), '播放设备'] = np.nan
    
    for _ in range(100):
        idx = random.randint(0, n_records - 1)
        df.loc[idx, '听歌时长(秒)'] = random.randint(-100, -1)
    
    for _ in range(200):
        idx = random.randint(0, n_records - 1)
        df.loc[idx, '听歌时长(秒)'] = df.loc[idx, '歌曲总时长(秒)'] + random.randint(10, 100)
    
    duplicates = df.sample(n=500).copy()
    df = pd.concat([df, duplicates], ignore_index=True)
    
    print(f"数据生成完成！实际数据量: {len(df)}条")
    print("=" * 60)
    
    return df


def clean_music_data(df):
    """
    数据清洗：处理缺失值、异常值、重复记录
    """
    print("\n" + "=" * 60)
    print("开始数据清洗...")
    print("=" * 60)
    
    print(f"\n原始数据量: {len(df)}条")
    
    print(f"\n1. 处理重复记录...")
    duplicates_before = df.duplicated().sum()
    print(f"   发现重复记录: {duplicates_before}条")
    df = df.drop_duplicates()
    print(f"   删除重复后数据量: {len(df)}条")
    
    print(f"\n2. 处理缺失值...")
    missing_before = df.isnull().sum()
    print(f"   各字段缺失值统计:")
    for col, count in missing_before.items():
        if count > 0:
            print(f"      {col}: {count}条")
    
    df['听歌时长(秒)'] = df['听歌时长(秒)'].fillna(df.groupby('歌曲ID')['听歌时长(秒)'].transform('median'))
    df['播放设备'] = df['播放设备'].fillna('手机')
    
    print(f"   缺失值处理完成")
    
    print(f"\n3. 处理异常值...")
    invalid_duration_neg = (df['听歌时长(秒)'] < 0).sum()
    invalid_duration_exceed = (df['听歌时长(秒)'] > df['歌曲总时长(秒)'] * 1.5).sum()
    print(f"   听歌时长<0的记录: {invalid_duration_neg}条")
    print(f"   听歌时长>歌曲总时长1.5倍的记录: {invalid_duration_exceed}条")
    
    df.loc[df['听歌时长(秒)'] < 0, '听歌时长(秒)'] = df.loc[df['听歌时长(秒)'] < 0, '歌曲总时长(秒)']
    df.loc[df['听歌时长(秒)'] > df['歌曲总时长(秒)'] * 1.5, '听歌时长(秒)'] = df.loc[df['听歌时长(秒)'] > df['歌曲总时长(秒)'] * 1.5, '歌曲总时长(秒)']
    
    df['是否完整播放'] = (df['听歌时长(秒)'] >= df['歌曲总时长(秒)'] * 0.9).astype(int)
    
    print(f"   异常值处理完成")
    
    print(f"\n清洗后数据量: {len(df)}条")
    print("=" * 60)
    
    return df


def analyze_music_data(df):
    """
    统计分析
    """
    print("\n" + "=" * 60)
    print("开始统计分析...")
    print("=" * 60)
    
    df['日期'] = df['听歌开始时间'].dt.date
    df['小时'] = df['听歌开始时间'].dt.hour
    df['星期'] = df['听歌开始时间'].dt.dayofweek
    df['月份'] = df['听歌开始时间'].dt.to_period('M')
    
    print("\n【1. 每日/每小时听歌趋势】")
    daily_stats = df.groupby('日期').agg({
        '用户ID': 'count',
        '听歌时长(秒)': 'sum'
    }).rename(columns={'用户ID': '听歌人次', '听歌时长(秒)': '总听歌时长(秒)'})
    daily_stats['总听歌时长(小时)'] = daily_stats['总听歌时长(秒)'] / 3600
    print(f"   日均听歌人次: {daily_stats['听歌人次'].mean():.0f}")
    print(f"   日均总听歌时长: {daily_stats['总听歌时长(小时)'].mean():.2f}小时")
    
    hourly_stats = df.groupby('小时').agg({
        '用户ID': 'count'
    }).rename(columns={'用户ID': '听歌人次'})
    peak_hour = hourly_stats['听歌人次'].idxmax()
    print(f"   听歌高峰时段: {peak_hour}点 (共{hourly_stats.loc[peak_hour, '听歌人次']}人次)")
    
    print("\n【2. 音乐类型分析】")
    type_stats = df.groupby('音乐类型').agg({
        '用户ID': 'count',
        '是否完整播放': 'mean'
    }).rename(columns={'用户ID': '播放量', '是否完整播放': '完整播放率'})
    type_stats['播放量占比(%)'] = (type_stats['播放量'] / type_stats['播放量'].sum() * 100).round(2)
    type_stats = type_stats.sort_values('播放量', ascending=False)
    print("   各类型播放量及完整播放率:")
    for idx, row in type_stats.iterrows():
        print(f"      {idx}: 播放量{row['播放量']}次({row['播放量占比(%)']}%), 完整播放率{row['完整播放率']:.2%}")
    
    print("\n【3. 歌曲热度Top10】")
    song_top10 = df.groupby(['歌曲ID', '歌曲名称', '歌手']).size().reset_index(name='播放量')
    song_top10 = song_top10.sort_values('播放量', ascending=False).head(10)
    for i, (_, row) in enumerate(song_top10.iterrows(), 1):
        print(f"   {i}. {row['歌曲名称']} - {row['歌手']}: {row['播放量']}次")
    
    print("\n【4. 歌手热度Top10】")
    artist_top10 = df.groupby('歌手').size().reset_index(name='播放量')
    artist_top10 = artist_top10.sort_values('播放量', ascending=False).head(10)
    for i, (_, row) in enumerate(artist_top10.iterrows(), 1):
        print(f"   {i}. {row['歌手']}: {row['播放量']}次")
    
    print("\n【5. 播放设备分析】")
    device_stats = df.groupby('播放设备').size().reset_index(name='用户数')
    device_stats['占比(%)'] = (device_stats['用户数'] / device_stats['用户数'].sum() * 100).round(2)
    for _, row in device_stats.iterrows():
        print(f"   {row['播放设备']}: {row['用户数']}人次({row['占比(%)']}%)")
    
    print("\n【6. 用户活跃度分层】")
    cutoff_date = df['听歌开始时间'].max() - timedelta(days=30)
    recent_df = df[df['听歌开始时间'] >= cutoff_date]
    user_listen_days = recent_df.groupby('用户ID')['日期'].nunique().reset_index(name='听歌天数')
    
    def get_activity_level(days):
        if days >= 20:
            return '高活跃'
        elif days >= 10:
            return '中活跃'
        else:
            return '低活跃'
    
    user_listen_days['活跃度分层'] = user_listen_days['听歌天数'].apply(get_activity_level)
    activity_stats = user_listen_days.groupby('活跃度分层').size().reset_index(name='用户数')
    activity_stats['占比(%)'] = (activity_stats['用户数'] / activity_stats['用户数'].sum() * 100).round(2)
    for _, row in activity_stats.iterrows():
        print(f"   {row['活跃度分层']}用户: {row['用户数']}人({row['占比(%)']}%)")
    
    print("\n统计分析完成！")
    print("=" * 60)
    
    return {
        'daily_stats': daily_stats,
        'hourly_stats': hourly_stats,
        'type_stats': type_stats,
        'song_top10': song_top10,
        'artist_top10': artist_top10,
        'device_stats': device_stats,
        'activity_stats': activity_stats,
        'df': df
    }


def create_visualizations(results):
    """
    创建可视化图表
    """
    print("\n" + "=" * 60)
    print("开始生成可视化图表...")
    print("=" * 60)
    
    df = results['df']
    
    print("\n1. 生成热力图：一周7天×24小时听歌人次矩阵")
    heatmap_data = df.groupby(['星期', '小时']).size().unstack(fill_value=0)
    
    plt.figure(figsize=(12, 6), dpi=300)
    im = plt.imshow(heatmap_data.values, cmap='YlOrRd', aspect='auto')
    
    plt.xticks(range(24), [f'{h}时' for h in range(24)], rotation=45)
    plt.yticks(range(7), ['周一', '周二', '周三', '周四', '周五', '周六', '周日'])
    plt.colorbar(im, label='听歌人次')
    plt.title('一周7天×24小时听歌人次热力图', fontsize=14, pad=20)
    plt.xlabel('小时')
    plt.ylabel('星期')
    
    for i in range(7):
        for j in range(24):
            plt.text(j, i, heatmap_data.values[i, j], ha='center', va='center', 
                    color='white' if heatmap_data.values[i, j] > heatmap_data.values.mean() else 'black',
                    fontsize=6)
    
    plt.tight_layout()
    plt.savefig('听歌时段热力图.png', dpi=300, bbox_inches='tight')
    plt.close()
    print("   已保存: 听歌时段热力图.png")
    
    print("\n2. 生成堆叠柱状图：不同音乐类型的月度播放量")
    monthly_type = df.groupby(['月份', '音乐类型']).size().unstack(fill_value=0)
    
    plt.figure(figsize=(12, 6), dpi=300)
    monthly_type.plot(kind='bar', stacked=True, ax=plt.gca(), colormap='tab20')
    plt.title('不同音乐类型月度播放量', fontsize=14, pad=20)
    plt.xlabel('月份')
    plt.ylabel('播放量')
    plt.legend(title='音乐类型', bbox_to_anchor=(1.05, 1), loc='upper left')
    plt.xticks(rotation=0)
    plt.tight_layout()
    plt.savefig('音乐类型月度播放量.png', dpi=300, bbox_inches='tight')
    plt.close()
    print("   已保存: 音乐类型月度播放量.png")
    
    print("\n3. 生成水平柱状图：歌曲热度Top10")
    song_top10 = results['song_top10'].sort_values('播放量', ascending=True)
    
    plt.figure(figsize=(12, 8), dpi=300)
    bars = plt.barh(range(len(song_top10)), song_top10['播放量'], color='#4A90E2')
    plt.yticks(range(len(song_top10)), [f"{row['歌曲名称']} - {row['歌手']}" for _, row in song_top10.iterrows()])
    plt.title('歌曲热度Top10排行', fontsize=14, pad=20)
    plt.xlabel('播放量')
    
    for i, bar in enumerate(bars):
        width = bar.get_width()
        plt.text(width, bar.get_y() + bar.get_height()/2, f'{int(width)}', 
                ha='left', va='center', fontsize=10)
    
    plt.tight_layout()
    plt.savefig('歌曲热度Top10.png', dpi=300, bbox_inches='tight')
    plt.close()
    print("   已保存: 歌曲热度Top10.png")
    
    print("\n4. 生成水平柱状图：歌手热度Top10")
    artist_top10 = results['artist_top10'].sort_values('播放量', ascending=True)
    
    plt.figure(figsize=(12, 8), dpi=300)
    bars = plt.barh(range(len(artist_top10)), artist_top10['播放量'], color='#E74C3C')
    plt.yticks(range(len(artist_top10)), artist_top10['歌手'])
    plt.title('歌手热度Top10排行', fontsize=14, pad=20)
    plt.xlabel('播放量')
    
    for i, bar in enumerate(bars):
        width = bar.get_width()
        plt.text(width, bar.get_y() + bar.get_height()/2, f'{int(width)}', 
                ha='left', va='center', fontsize=10)
    
    plt.tight_layout()
    plt.savefig('歌手热度Top10.png', dpi=300, bbox_inches='tight')
    plt.close()
    print("   已保存: 歌手热度Top10.png")
    
    print("\n5. 生成饼图：音乐类型播放量占比")
    type_stats = results['type_stats']
    
    plt.figure(figsize=(10, 8), dpi=300)
    colors = ['#FF6B6B', '#4ECDC4', '#45B7D1', '#96CEB4', '#FFEAA7', '#DDA0DD']
    wedges, texts, autotexts = plt.pie(
        type_stats['播放量'], 
        labels=type_stats.index,
        autopct='%1.1f%%',
        colors=colors,
        startangle=90
    )
    plt.title('音乐类型播放量占比', fontsize=14, pad=20)
    
    for autotext in autotexts:
        autotext.set_color('white')
        autotext.set_fontweight('bold')
    
    plt.axis('equal')
    plt.tight_layout()
    plt.savefig('音乐类型占比饼图.png', dpi=300, bbox_inches='tight')
    plt.close()
    print("   已保存: 音乐类型占比饼图.png")
    
    print("\n6. 生成饼图：播放设备占比")
    device_stats = results['device_stats'].set_index('播放设备')
    
    plt.figure(figsize=(10, 8), dpi=300)
    colors = ['#3498DB', '#2ECC71', '#F39C12']
    wedges, texts, autotexts = plt.pie(
        device_stats['用户数'], 
        labels=device_stats.index,
        autopct='%1.1f%%',
        colors=colors,
        startangle=90
    )
    plt.title('播放设备用户占比', fontsize=14, pad=20)
    
    for autotext in autotexts:
        autotext.set_color('white')
        autotext.set_fontweight('bold')
    
    plt.axis('equal')
    plt.tight_layout()
    plt.savefig('播放设备占比饼图.png', dpi=300, bbox_inches='tight')
    plt.close()
    print("   已保存: 播放设备占比饼图.png")
    
    print("\n所有图表生成完成！")
    print("=" * 60)


def main():
    """
    主函数
    """
    print("\n" + "=" * 60)
    print("    在线音乐平台用户听歌数据分析系统")
    print("=" * 60)
    
    df = generate_music_data(150000)
    
    df_cleaned = clean_music_data(df)
    
    results = analyze_music_data(df_cleaned)
    
    create_visualizations(results)
    
    print("\n" + "=" * 60)
    print("    数据分析全部完成！")
    print("=" * 60)
    print("\n输出文件清单：")
    print("  - music_analysis.py (本代码文件)")
    print("  - 听歌时段热力图.png")
    print("  - 音乐类型月度播放量.png")
    print("  - 歌曲热度Top10.png")
    print("  - 歌手热度Top10.png")
    print("  - 音乐类型占比饼图.png")
    print("  - 播放设备占比饼图.png")
    print("\n" + "=" * 60)


if __name__ == "__main__":
    main()
