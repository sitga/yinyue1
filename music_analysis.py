# -*- coding: utf-8 -*-
"""
在线音乐平台用户听歌数据分析
功能：数据生成、清洗、统计分析与可视化
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from datetime import datetime, timedelta
import random
import os

# 设置中文显示
plt.rcParams['font.sans-serif'] = ['SimHei', 'Microsoft YaHei', 'Arial Unicode MS']
plt.rcParams['axes.unicode_minus'] = False

# 设置随机种子以确保可重复性
np.random.seed(42)
random.seed(42)


# ==================== 1. 数据生成模块 ====================

def generate_music_data(n_records=150000, start_date=None, end_date=None):
    """
    模拟生成音乐平台用户听歌数据
    
    参数:
        n_records: 记录数量，默认15万条
        start_date: 开始日期，默认2个月前
        end_date: 结束日期，默认今天
    
    返回:
        DataFrame: 包含用户听歌记录的数据框
    """
    if end_date is None:
        end_date = datetime.now()
    if start_date is None:
        start_date = end_date - timedelta(days=60)
    
    # 定义音乐类型
    genres = ['流行', '摇滚', '古典', '民谣', '电子', '说唱']
    genre_weights = [0.35, 0.15, 0.08, 0.12, 0.18, 0.12]  # 流行最受欢迎
    
    # 定义播放设备
    devices = ['手机', '电脑', '平板']
    device_weights = [0.65, 0.25, 0.10]  # 手机使用最多
    
    # 定义歌手库（模拟真实歌手）
    artists_pool = {
        '流行': ['周杰伦', '林俊杰', '邓紫棋', '薛之谦', '毛不易', '李荣浩', '张靓颖', '张杰'],
        '摇滚': ['五月天', 'Beyond', '汪峰', '崔健', '新裤子', '痛仰乐队', '万能青年旅店'],
        '古典': ['郎朗', '李云迪', '维也纳爱乐乐团', '柏林爱乐乐团', '马友友'],
        '民谣': ['赵雷', '宋冬野', '陈粒', '马頔', '尧十三', '花粥', '房东的猫'],
        '电子': ['Alan Walker', 'Marshmello', 'Avicii', 'Martin Garrix', '徐梦圆'],
        '说唱': ['GAI', '马思唯', 'Jony J', 'Tizzy T', '艾热', 'VAVA', 'GALI']
    }
    
    # 定义歌曲库（每个歌手对应若干歌曲）
    songs_pool = {
        '周杰伦': ['晴天', '七里香', '稻香', '青花瓷', '告白气球'],
        '林俊杰': ['江南', '可惜没如果', '修炼爱情', '她说', '不为谁而作的歌'],
        '邓紫棋': ['光年之外', '倒数', '来自天堂的魔鬼', '泡沫', '喜欢你'],
        '薛之谦': ['演员', '丑八怪', '刚刚好', '绅士', '认真的雪'],
        '毛不易': ['消愁', '像我这样的人', '平凡的一天', '借', '一荤一素'],
        '李荣浩': ['年少有为', '模特', '不将就', '李白', '乌梅子酱'],
        '张靓颖': ['画心', '如果这就是爱情', '我的梦', '终于等到你', '如果爱下去'],
        '张杰': ['逆战', '这就是爱', '他不懂', '天下', '最美的太阳'],
        '五月天': ['倔强', '知足', '温柔', '突然好想你', '后来的我们'],
        'Beyond': ['海阔天空', '光辉岁月', '真的爱你', '喜欢你', '大地'],
        '汪峰': ['存在', '怒放的生命', '北京北京', '春天里', '飞得更高'],
        '崔健': ['一无所有', '花房姑娘', '假行僧', '新长征路上的摇滚'],
        '新裤子': ['没有理想的人不伤心', '生活因你而火热', '你要跳舞吗'],
        '痛仰乐队': ['西湖', '再见杰克', '公路之歌', '愿爱无忧'],
        '万能青年旅店': ['杀死那个石家庄人', '十万嬉皮', '揪心的玩笑'],
        '郎朗': ['黄河钢琴协奏曲', '肖邦夜曲', '李斯特狂想曲'],
        '李云迪': ['月光奏鸣曲', '悲怆奏鸣曲', '热情奏鸣曲'],
        '维也纳爱乐乐团': ['蓝色多瑙河', '春之声圆舞曲', '皇帝圆舞曲'],
        '柏林爱乐乐团': ['命运交响曲', '英雄交响曲', '田园交响曲'],
        '马友友': ['天鹅', '圣母颂', '爱的礼赞'],
        '赵雷': ['成都', '南方姑娘', '理想', '画', '鼓楼'],
        '宋冬野': ['斑马斑马', '董小姐', '安和桥', '莉莉安', '鸽子'],
        '陈粒': ['小半', '奇妙能力歌', '易燃易爆炸', '走马', '光'],
        '马頔': ['南山南', '傲寒', '时间里的', '孤鸟的歌'],
        '尧十三': ['北方女王', '瞎子', '二孃', '龙港秘密'],
        '花粥': ['盗将行', '出山', '归去来兮', '遥不可及的你'],
        '房东的猫': ['云烟成雨', '秋酿', '美好事物', '下一站茶山刘'],
        'Alan Walker': ['Faded', 'Alone', 'Darkside', 'On My Way', 'Spectre'],
        'Marshmello': ['Alone', 'Happier', 'Wolves', 'Silence', 'Friends'],
        'Avicii': ['Wake Me Up', 'Levels', 'Hey Brother', 'Waiting For Love'],
        'Martin Garrix': ['Animals', 'Scared to be Lonely', 'There For You', 'Ocean'],
        '徐梦圆': ['China-X', 'China-P', 'Color-X', '仲夏夜之梦'],
        'GAI': ['沧海一声笑', '华夏', '空城计', '火锅底料', '兰花草'],
        '马思唯': ['崂山道士', 'Made in China', '黑马王子', '豆瓣酱'],
        'Jony J': ['不用去猜', '奴隶', '喜新恋旧', 'My Style'],
        'Tizzy T': ['头文字T', 'Party是我家', '几乎成名', '想把你留在这里'],
        '艾热': ['星球坠落', '乌云中', '巨人', '用音乐安慰你'],
        'VAVA': ['我的新衣', 'Life is a struggle', 'Queen is back'],
        'GALI': ['70%', '水晶', '悬浮术', '珍珠幻象']
    }
    
    # 生成用户ID（模拟5000个用户）
    n_users = 5000
    user_ids = [f'U{str(i).zfill(5)}' for i in range(1, n_users + 1)]
    
    # 生成时间范围
    time_range = (end_date - start_date).total_seconds()
    
    # 生成数据
    data = []
    
    for i in range(n_records):
        # 随机选择音乐类型
        genre = np.random.choice(genres, p=genre_weights)
        
        # 随机选择歌手
        artist = random.choice(artists_pool[genre])
        
        # 随机选择歌曲
        song = random.choice(songs_pool[artist])
        
        # 生成听歌时间（模拟用户活跃时段分布）
        # 工作日和周末有不同的活跃模式
        random_seconds = random.uniform(0, time_range)
        listen_time = start_date + timedelta(seconds=random_seconds)
        
        # 歌曲总时长（秒）：2-6分钟
        song_duration = random.randint(120, 360)
        
        # 听歌时长：根据是否完整播放决定
        # 模拟完整播放率约60%
        if random.random() < 0.6:
            # 完整播放（听歌时长 >= 歌曲总时长 * 0.9）
            listen_duration = random.randint(int(song_duration * 0.9), song_duration + 30)
            is_complete = True
        else:
            # 未完整播放
            listen_duration = random.randint(10, int(song_duration * 0.85))
            is_complete = False
        
        # 播放设备
        device = np.random.choice(devices, p=device_weights)
        
        # 用户ID（部分用户更活跃）
        # 使用幂律分布模拟活跃用户集中现象
        user_idx = int(np.random.power(2) * n_users)
        user_idx = min(user_idx, n_users - 1)
        user_id = user_ids[user_idx]
        
        data.append({
            '用户ID': user_id,
            '歌曲ID': f'S{hash(song + artist) % 100000:05d}',
            '歌曲名称': song,
            '歌手': artist,
            '音乐类型': genre,
            '听歌开始时间': listen_time,
            '听歌时长(秒)': listen_duration,
            '歌曲总时长(秒)': song_duration,
            '是否完整播放': is_complete,
            '播放设备': device
        })
    
    df = pd.DataFrame(data)
    
    # 添加一些缺失值（约1%）
    missing_indices = np.random.choice(df.index, size=int(len(df) * 0.01), replace=False)
    df.loc[missing_indices[:len(missing_indices)//3], '播放设备'] = np.nan
    df.loc[missing_indices[len(missing_indices)//3:2*len(missing_indices)//3], '听歌时长(秒)'] = np.nan
    
    # 添加一些异常值（约0.5%）
    outlier_indices = np.random.choice(df.index, size=int(len(df) * 0.005), replace=False)
    # 听歌时长 > 歌曲总时长
    df.loc[outlier_indices[:len(outlier_indices)//2], '听歌时长(秒)'] = df.loc[outlier_indices[:len(outlier_indices)//2], '歌曲总时长(秒)'] + random.randint(60, 300)
    # 听歌时长 < 0
    df.loc[outlier_indices[len(outlier_indices)//2:], '听歌时长(秒)'] = -random.randint(1, 30)
    
    # 添加一些重复记录（约0.3%）
    duplicate_indices = np.random.choice(df.index, size=int(len(df) * 0.003), replace=False)
    duplicates = df.loc[duplicate_indices].copy()
    df = pd.concat([df, duplicates], ignore_index=True)
    
    return df


# ==================== 2. 数据清洗模块 ====================

def clean_data(df):
    """
    清洗音乐听歌数据
    
    参数:
        df: 原始数据DataFrame
    
    返回:
        DataFrame: 清洗后的数据
    """
    print("=" * 50)
    print("数据清洗报告")
    print("=" * 50)
    
    original_count = len(df)
    print(f"原始数据量: {original_count} 条")
    
    # 1. 处理缺失值
    missing_before = df.isnull().sum()
    print(f"\n缺失值统计（清洗前）:")
    print(missing_before[missing_before > 0])
    
    # 删除关键字段缺失的记录
    df = df.dropna(subset=['用户ID', '歌曲ID', '听歌开始时间'])
    
    # 填充播放设备缺失值
    df['播放设备'] = df['播放设备'].fillna('未知')
    
    # 填充听歌时长缺失值（使用歌曲总时长的60%作为估计）
    df['听歌时长(秒)'] = df['听歌时长(秒)'].fillna(df['歌曲总时长(秒)'] * 0.6)
    
    print(f"\n缺失值处理后数据量: {len(df)} 条")
    
    # 2. 处理异常值
    # 听歌时长 > 歌曲总时长（超过10秒认为是异常）
    abnormal_duration_high = df[df['听歌时长(秒)'] > df['歌曲总时长(秒)'] + 10]
    print(f"\n听歌时长超过歌曲总时长的记录: {len(abnormal_duration_high)} 条")
    # 修正：将听歌时长限制为歌曲总时长
    df.loc[abnormal_duration_high.index, '听歌时长(秒)'] = df.loc[abnormal_duration_high.index, '歌曲总时长(秒)']
    
    # 听歌时长 < 0
    abnormal_duration_low = df[df['听歌时长(秒)'] < 0]
    print(f"听歌时长为负数的记录: {len(abnormal_duration_low)} 条")
    # 删除这些记录
    df = df[df['听歌时长(秒)'] >= 0]
    
    # 听歌时长过短（少于5秒，可能是误触）
    short_listen = df[df['听歌时长(秒)'] < 5]
    print(f"听歌时长少于5秒的记录: {len(short_listen)} 条")
    df = df[df['听歌时长(秒)'] >= 5]
    
    print(f"\n异常值处理后数据量: {len(df)} 条")
    
    # 3. 处理重复记录
    duplicates = df.duplicated().sum()
    print(f"\n重复记录数: {duplicates} 条")
    df = df.drop_duplicates()
    print(f"去重后数据量: {len(df)} 条")
    
    # 4. 重新计算是否完整播放
    # 完整播放定义：听歌时长 >= 歌曲总时长 * 0.9
    df['是否完整播放'] = df['听歌时长(秒)'] >= df['歌曲总时长(秒)'] * 0.9
    
    # 5. 添加辅助字段
    df['日期'] = df['听歌开始时间'].dt.date
    df['小时'] = df['听歌开始时间'].dt.hour
    df['星期'] = df['听歌开始时间'].dt.dayofweek  # 0=周一, 6=周日
    df['星期名称'] = df['听歌开始时间'].dt.day_name()
    # 转换为中文星期
    weekday_map = {'Monday': '周一', 'Tuesday': '周二', 'Wednesday': '周三', 
                   'Thursday': '周四', 'Friday': '周五', 'Saturday': '周六', 'Sunday': '周日'}
    df['星期名称'] = df['星期名称'].map(weekday_map)
    
    final_count = len(df)
    print(f"\n清洗完成!")
    print(f"最终数据量: {final_count} 条")
    print(f"数据清洗率: {(1 - final_count/original_count)*100:.2f}%")
    print("=" * 50)
    
    return df


# ==================== 3. 统计分析模块 ====================

def analyze_data(df):
    """
    对音乐数据进行统计分析
    
    参数:
        df: 清洗后的数据DataFrame
    
    返回:
        dict: 包含各类统计结果的字典
    """
    results = {}
    
    print("\n" + "=" * 50)
    print("统计分析报告")
    print("=" * 50)
    
    # 1. 每日/每小时听歌人次、总听歌时长趋势
    daily_stats = df.groupby('日期').agg({
        '用户ID': 'count',
        '听歌时长(秒)': 'sum'
    }).rename(columns={'用户ID': '听歌人次', '听歌时长(秒)': '总听歌时长(秒)'})
    daily_stats['总听歌时长(小时)'] = daily_stats['总听歌时长(秒)'] / 3600
    results['daily_stats'] = daily_stats
    
    hourly_stats = df.groupby('小时').agg({
        '用户ID': 'count',
        '听歌时长(秒)': 'sum'
    }).rename(columns={'用户ID': '听歌人次', '听歌时长(秒)': '总听歌时长(秒)'})
    results['hourly_stats'] = hourly_stats
    
    print("\n【每日听歌趋势】（最近7天）")
    print(daily_stats.tail(7))
    
    # 2. 不同音乐类型的播放量占比、平均完整播放率
    genre_stats = df.groupby('音乐类型').agg({
        '用户ID': 'count',
        '是否完整播放': 'mean'
    }).rename(columns={'用户ID': '播放量', '是否完整播放': '完整播放率'})
    genre_stats['播放量占比'] = genre_stats['播放量'] / genre_stats['播放量'].sum()
    genre_stats = genre_stats.sort_values('播放量', ascending=False)
    results['genre_stats'] = genre_stats
    
    print("\n【音乐类型统计】")
    print(genre_stats)
    
    # 3. 歌曲热度Top10排行（按播放量）
    song_stats = df.groupby(['歌曲名称', '歌手']).agg({
        '用户ID': 'count',
        '是否完整播放': 'mean'
    }).rename(columns={'用户ID': '播放量', '是否完整播放': '完整播放率'})
    song_stats = song_stats.sort_values('播放量', ascending=False)
    top10_songs = song_stats.head(10)
    results['top10_songs'] = top10_songs
    
    print("\n【歌曲热度Top10】")
    for idx, (row_idx, row) in enumerate(top10_songs.iterrows(), 1):
        print(f"{idx}. {row_idx[0]} - {row_idx[1]} | 播放量: {row['播放量']} | 完整播放率: {row['完整播放率']:.2%}")
    
    # 4. 歌手热度Top10排行（按播放量）
    artist_stats = df.groupby('歌手').agg({
        '用户ID': 'count',
        '是否完整播放': 'mean'
    }).rename(columns={'用户ID': '播放量', '是否完整播放': '完整播放率'})
    artist_stats = artist_stats.sort_values('播放量', ascending=False)
    top10_artists = artist_stats.head(10)
    results['top10_artists'] = top10_artists
    
    print("\n【歌手热度Top10】")
    for idx, (artist, row) in enumerate(top10_artists.iterrows(), 1):
        print(f"{idx}. {artist} | 播放量: {row['播放量']} | 完整播放率: {row['完整播放率']:.2%}")
    
    # 5. 不同播放设备的用户占比
    device_stats = df['播放设备'].value_counts()
    device_ratio = device_stats / device_stats.sum()
    results['device_stats'] = device_stats
    results['device_ratio'] = device_ratio
    
    print("\n【播放设备统计】")
    for device, count in device_stats.items():
        print(f"{device}: {count} 次 ({count/len(df):.2%})")
    
    # 6. 用户活跃度分层（高/中/低活跃用户，按近30天听歌天数划分）
    # 计算每个用户的听歌天数
    user_activity = df.groupby('用户ID')['日期'].nunique().reset_index()
    user_activity.columns = ['用户ID', '听歌天数']
    
    # 定义活跃度分层
    # 高活跃：听歌天数 >= 20天
    # 中活跃：听歌天数 10-19天
    # 低活跃：听歌天数 < 10天
    def classify_activity(days):
        if days >= 20:
            return '高活跃用户'
        elif days >= 10:
            return '中活跃用户'
        else:
            return '低活跃用户'
    
    user_activity['活跃度分层'] = user_activity['听歌天数'].apply(classify_activity)
    activity_distribution = user_activity['活跃度分层'].value_counts()
    results['user_activity'] = user_activity
    results['activity_distribution'] = activity_distribution
    
    print("\n【用户活跃度分层】")
    for level, count in activity_distribution.items():
        print(f"{level}: {count} 人 ({count/len(user_activity):.2%})")
    
    # 7. 一周7天×24小时的听歌人次矩阵（用于热力图）
    heatmap_data = df.groupby(['星期', '小时']).size().unstack(fill_value=0)
    # 重新排序星期（周一到周日）
    heatmap_data = heatmap_data.reindex([0, 1, 2, 3, 4, 5, 6])
    heatmap_data.index = ['周一', '周二', '周三', '周四', '周五', '周六', '周日']
    results['heatmap_data'] = heatmap_data
    
    print("\n【听歌时段热力图数据】（部分）")
    print(heatmap_data.iloc[:, :6])  # 显示前6小时
    
    print("\n" + "=" * 50)
    
    return results


# ==================== 4. 可视化模块 ====================

def create_visualizations(df, results, output_dir='./output'):
    """
    创建数据可视化图表
    
    参数:
        df: 清洗后的数据DataFrame
        results: 统计分析结果字典
        output_dir: 图表输出目录
    """
    # 创建输出目录
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
    
    print("\n正在生成可视化图表...")
    
    # 1. 热力图：一周7天×24小时的听歌人次矩阵
    fig, ax = plt.subplots(figsize=(16, 6))
    heatmap_data = results['heatmap_data']
    
    im = ax.imshow(heatmap_data.values, cmap='YlOrRd', aspect='auto')
    
    # 设置坐标轴
    ax.set_xticks(range(24))
    ax.set_xticklabels([f'{h}:00' for h in range(24)])
    ax.set_yticks(range(7))
    ax.set_yticklabels(heatmap_data.index)
    
    # 添加数值标注
    for i in range(7):
        for j in range(24):
            text = ax.text(j, i, int(heatmap_data.iloc[i, j]),
                          ha="center", va="center", color="black", fontsize=6)
    
    ax.set_title('一周7天×24小时听歌人次热力图', fontsize=14, fontweight='bold', pad=20)
    ax.set_xlabel('小时', fontsize=12)
    ax.set_ylabel('星期', fontsize=12)
    
    # 添加颜色条
    cbar = plt.colorbar(im, ax=ax)
    cbar.set_label('听歌人次', fontsize=10)
    
    plt.tight_layout()
    plt.savefig(f'{output_dir}/heatmap_listening_time.png', dpi=300, bbox_inches='tight')
    plt.close()
    print(f"✓ 热力图已保存: {output_dir}/heatmap_listening_time.png")
    
    # 2. 堆叠柱状图：不同音乐类型的月度播放量
    df['年月'] = df['听歌开始时间'].dt.to_period('M')
    monthly_genre = df.groupby(['年月', '音乐类型']).size().unstack(fill_value=0)
    
    fig, ax = plt.subplots(figsize=(12, 6))
    monthly_genre.plot(kind='bar', stacked=True, ax=ax, 
                       colormap='Set3', width=0.7)
    ax.set_title('不同音乐类型的月度播放量', fontsize=14, fontweight='bold', pad=20)
    ax.set_xlabel('月份', fontsize=12)
    ax.set_ylabel('播放量', fontsize=12)
    ax.legend(title='音乐类型', bbox_to_anchor=(1.05, 1), loc='upper left')
    ax.set_xticklabels([str(p) for p in monthly_genre.index], rotation=45)
    
    plt.tight_layout()
    plt.savefig(f'{output_dir}/stacked_bar_monthly_genre.png', dpi=300, bbox_inches='tight')
    plt.close()
    print(f"✓ 堆叠柱状图已保存: {output_dir}/stacked_bar_monthly_genre.png")
    
    # 3. 水平柱状图：歌曲热度Top10
    fig, ax = plt.subplots(figsize=(12, 8))
    top10_songs = results['top10_songs'].head(10)
    song_labels = [f"{idx[0]}\n{idx[1]}" for idx in top10_songs.index]
    
    bars = ax.barh(range(len(top10_songs)), top10_songs['播放量'].values, 
                   color='steelblue', edgecolor='navy', linewidth=0.5)
    ax.set_yticks(range(len(top10_songs)))
    ax.set_yticklabels(song_labels, fontsize=10)
    ax.invert_yaxis()
    ax.set_xlabel('播放量', fontsize=12)
    ax.set_title('歌曲热度Top10排行', fontsize=14, fontweight='bold', pad=20)
    
    # 添加数值标签
    for i, (bar, val) in enumerate(zip(bars, top10_songs['播放量'].values)):
        ax.text(val + max(top10_songs['播放量']) * 0.01, i, str(val), 
                va='center', fontsize=9)
    
    plt.tight_layout()
    plt.savefig(f'{output_dir}/horizontal_bar_top10_songs.png', dpi=300, bbox_inches='tight')
    plt.close()
    print(f"✓ 歌曲热度Top10图已保存: {output_dir}/horizontal_bar_top10_songs.png")
    
    # 4. 水平柱状图：歌手热度Top10
    fig, ax = plt.subplots(figsize=(12, 8))
    top10_artists = results['top10_artists'].head(10)
    
    bars = ax.barh(range(len(top10_artists)), top10_artists['播放量'].values, 
                   color='coral', edgecolor='darkred', linewidth=0.5)
    ax.set_yticks(range(len(top10_artists)))
    ax.set_yticklabels(top10_artists.index, fontsize=11)
    ax.invert_yaxis()
    ax.set_xlabel('播放量', fontsize=12)
    ax.set_title('歌手热度Top10排行', fontsize=14, fontweight='bold', pad=20)
    
    # 添加数值标签
    for i, (bar, val) in enumerate(zip(bars, top10_artists['播放量'].values)):
        ax.text(val + max(top10_artists['播放量']) * 0.01, i, str(val), 
                va='center', fontsize=9)
    
    plt.tight_layout()
    plt.savefig(f'{output_dir}/horizontal_bar_top10_artists.png', dpi=300, bbox_inches='tight')
    plt.close()
    print(f"✓ 歌手热度Top10图已保存: {output_dir}/horizontal_bar_top10_artists.png")
    
    # 5. 饼图：音乐类型播放量占比
    fig, ax = plt.subplots(figsize=(10, 8))
    genre_stats = results['genre_stats']
    colors = plt.cm.Set3(range(len(genre_stats)))
    
    wedges, texts, autotexts = ax.pie(genre_stats['播放量'], 
                                       labels=genre_stats.index,
                                       autopct='%1.1f%%',
                                       startangle=90,
                                       colors=colors,
                                       explode=[0.02] * len(genre_stats),
                                       shadow=True)
    
    # 设置字体大小
    for text in texts:
        text.set_fontsize(11)
    for autotext in autotexts:
        autotext.set_fontsize(10)
        autotext.set_fontweight('bold')
    
    ax.set_title('音乐类型播放量占比', fontsize=14, fontweight='bold', pad=20)
    
    plt.tight_layout()
    plt.savefig(f'{output_dir}/pie_genre_distribution.png', dpi=300, bbox_inches='tight')
    plt.close()
    print(f"✓ 音乐类型饼图已保存: {output_dir}/pie_genre_distribution.png")
    
    # 6. 饼图：播放设备占比
    fig, ax = plt.subplots(figsize=(10, 8))
    device_stats = results['device_stats']
    colors_device = ['#ff9999', '#66b3ff', '#99ff99']
    
    wedges, texts, autotexts = ax.pie(device_stats.values, 
                                       labels=device_stats.index,
                                       autopct='%1.1f%%',
                                       startangle=90,
                                       colors=colors_device,
                                       explode=[0.03] * len(device_stats),
                                       shadow=True)
    
    for text in texts:
        text.set_fontsize(11)
    for autotext in autotexts:
        autotext.set_fontsize(10)
        autotext.set_fontweight('bold')
    
    ax.set_title('播放设备占比', fontsize=14, fontweight='bold', pad=20)
    
    plt.tight_layout()
    plt.savefig(f'{output_dir}/pie_device_distribution.png', dpi=300, bbox_inches='tight')
    plt.close()
    print(f"✓ 播放设备饼图已保存: {output_dir}/pie_device_distribution.png")
    
    # 7. 额外：用户活跃度分层柱状图
    fig, ax = plt.subplots(figsize=(10, 6))
    activity_distribution = results['activity_distribution']
    colors_activity = ['#ff6b6b', '#feca57', '#48dbfb']
    
    bars = ax.bar(activity_distribution.index, activity_distribution.values, 
                  color=colors_activity, edgecolor='gray', linewidth=1)
    
    ax.set_ylabel('用户数', fontsize=12)
    ax.set_title('用户活跃度分层统计', fontsize=14, fontweight='bold', pad=20)
    
    # 添加数值标签
    for bar, val in zip(bars, activity_distribution.values):
        height = bar.get_height()
        ax.text(bar.get_x() + bar.get_width()/2., height,
                f'{val}\n({val/activity_distribution.sum():.1%})',
                ha='center', va='bottom', fontsize=10)
    
    plt.tight_layout()
    plt.savefig(f'{output_dir}/bar_user_activity.png', dpi=300, bbox_inches='tight')
    plt.close()
    print(f"✓ 用户活跃度图已保存: {output_dir}/bar_user_activity.png")
    
    # 8. 额外：每日听歌趋势折线图
    fig, ax1 = plt.subplots(figsize=(14, 6))
    daily_stats = results['daily_stats']
    
    color1 = 'tab:blue'
    ax1.set_xlabel('日期', fontsize=12)
    ax1.set_ylabel('听歌人次', color=color1, fontsize=12)
    ax1.plot(range(len(daily_stats)), daily_stats['听歌人次'].values, 
             color=color1, linewidth=2, marker='o', markersize=3, label='听歌人次')
    ax1.tick_params(axis='y', labelcolor=color1)
    ax1.tick_params(axis='x', rotation=45)
    
    ax2 = ax1.twinx()
    color2 = 'tab:red'
    ax2.set_ylabel('总听歌时长(小时)', color=color2, fontsize=12)
    ax2.plot(range(len(daily_stats)), daily_stats['总听歌时长(小时)'].values, 
             color=color2, linewidth=2, marker='s', markersize=3, label='总听歌时长')
    ax2.tick_params(axis='y', labelcolor=color2)
    
    ax1.set_title('每日听歌趋势', fontsize=14, fontweight='bold', pad=20)
    
    # 设置x轴标签（每7天显示一个）
    step = max(1, len(daily_stats) // 10)
    ax1.set_xticks(range(0, len(daily_stats), step))
    ax1.set_xticklabels([str(daily_stats.index[i]) for i in range(0, len(daily_stats), step)], rotation=45)
    
    fig.tight_layout()
    plt.savefig(f'{output_dir}/line_daily_trend.png', dpi=300, bbox_inches='tight')
    plt.close()
    print(f"✓ 每日趋势图已保存: {output_dir}/line_daily_trend.png")
    
    print(f"\n所有图表已保存到目录: {output_dir}/")


# ==================== 主程序 ====================

def main():
    """
    主程序入口
    """
    print("=" * 60)
    print("在线音乐平台用户听歌数据分析系统")
    print("=" * 60)
    
    # 1. 生成数据
    print("\n【步骤1】正在生成模拟数据...")
    df = generate_music_data(n_records=150000)
    print(f"数据生成完成！共 {len(df)} 条记录")
    
    # 显示数据样本
    print("\n数据样本预览:")
    print(df.head())
    print(f"\n数据字段: {list(df.columns)}")
    
    # 2. 数据清洗
    print("\n【步骤2】正在清洗数据...")
    df_clean = clean_data(df)
    
    # 3. 统计分析
    print("\n【步骤3】正在进行统计分析...")
    results = analyze_data(df_clean)
    
    # 4. 可视化
    print("\n【步骤4】正在生成可视化图表...")
    create_visualizations(df_clean, results)
    
    print("\n" + "=" * 60)
    print("数据分析完成！所有结果已保存。")
    print("=" * 60)
    
    return df_clean, results


if __name__ == "__main__":
    df, results = main()
