"""
Fintech & Crypto Gateway AML Case Study - Synthetic Data Generator
Bu betik, risk analitiği ve SQL forenzik süreçlerini test etmek amacıyla 
gerçekçi anomaliler içeren sentetik veri kümeleri üretir.
"""

import pandas as pd
import numpy as np
import random
from datetime import datetime, timedelta

# Sonuçların her çalıştırmada tutarlı olması için seed sabitliyoruz
random.seed(42)
np.random.seed(42)

# Veri hacmi parametreleri
num_users = 2000
num_deposits = 30000
num_withdrawals = 20000

print("⏳ Sentetik veri seti üretimi başlatıldı...")

# ---------------------------------------------------------
# 1. KULLANICI (USERS) TABLOSU
# ---------------------------------------------------------
user_ids = [f"USR_{str(i).zfill(4)}" for i in range(1, num_users + 1)]
signup_start_date = datetime(2026, 1, 1)

users_data = {
    "user_id": user_ids,
    "signup_date": [signup_start_date + timedelta(days=random.randint(0, 120)) for _ in range(num_users)],
    "kyc_status": np.random.choice(["Approved", "Pending", "Failed"], num_users, p=[0.85, 0.10, 0.05]),
    "risk_score_tier": np.random.choice(["Low", "Medium", "High"], num_users, p=[0.70, 0.25, 0.05])
}
df_users = pd.DataFrame(users_data)

# ---------------------------------------------------------
# 2. MEŞRU (NORMAL) FİNANSAL TRAFİK
# ---------------------------------------------------------
start_analysis_date = datetime(2026, 5, 1)

# Normal Para Yükleme İşlemleri (Deposits)
dep_records = []
for i in range(1, num_deposits + 1):
    uid = random.choice(user_ids)
    tx_time = start_analysis_date + timedelta(days=random.randint(0, 30), hours=random.randint(0, 23), minutes=random.randint(0, 59))
    amount = round(random.uniform(100, 45000), 2)
    method = random.choice(["Bank_Transfer", "Credit_Card", "Papara"])
    dep_records.append([f"DEP_{str(i).zfill(5)}", uid, amount, method, tx_time])

df_deposits = pd.DataFrame(dep_records, columns=["tx_id", "user_id", "amount", "payment_method", "timestamp"])

# Normal Kripto Borsasına Çıkış İşlemleri (Withdrawals)
wd_records = []
exchanges = ["Binance", "BTCTurk", "Paribu", "Gate.io"]
for i in range(1, num_withdrawals + 1):
    uid = random.choice(user_ids)
    tx_time = start_analysis_date + timedelta(days=random.randint(0, 30), hours=random.randint(0, 23), minutes=random.randint(0, 59))
    amount = round(random.uniform(50, 40000), 2)
    exchange = random.choice(exchanges)
    crypto_addr = f"0x{random.randint(100000, 999999)}...{random.randint(1000, 9999)}"
    wd_records.append([f"WTH_{str(i).zfill(5)}", uid, amount, exchange, crypto_addr, tx_time])

df_withdrawals = pd.DataFrame(wd_records, columns=["withdrawal_id", "user_id", "amount", "destination_exchange", "crypto_address", "timestamp"])

# ---------------------------------------------------------
# 3. ANOMALİ ENJEKSİYONU (KARA PARA AKLAMA SENARYOLARI)
# ---------------------------------------------------------
print("🦹 Şüpheli işlemler (Structuring & Money Mule) enjekte ediliyor...")

# Geçici listeler (Hafıza hatasını önlemek için)
anomalous_deposits = []
anomalous_withdrawals = []

# Senaryo A: Structuring (Yasal Bildirim Sınırı Altında Kalma)
structuring_users = random.sample(user_ids, 5)
dep_id_counter = num_deposits + 1
wth_id_counter = num_withdrawals + 1

for uid in structuring_users:
    base_time = datetime(2026, 5, 15, 14, 0, 0)
    target_crypto = f"0xCRIMINAL_{uid[-4:]}"
    
    for j in range(4):
        base_time += timedelta(minutes=random.randint(5, 15))
        amt_dep = round(random.uniform(96000, 99500), 2)
        anomalous_deposits.append([f"DEP_{str(dep_id_counter).zfill(5)}", uid, amt_dep, "Bank_Transfer", base_time])
        dep_id_counter += 1
        
        base_time += timedelta(minutes=random.randint(1, 3))
        amt_wth = round(amt_dep - random.uniform(10, 50), 2)
        anomalous_withdrawals.append([f"WTH_{str(wth_id_counter).zfill(5)}", uid, amt_wth, "Binance", target_crypto, base_time])
        wth_id_counter += 1

# Senaryo B: Money Mule (Yeni Hesap + Hızlı Fon Döngüsü)
mule_users = random.sample(user_ids, 8)
df_users.loc[df_users["user_id"].isin(mule_users), "signup_date"] = datetime(2026, 5, 20)

for uid in mule_users:
    mule_time = datetime(2026, 5, 21, 10, 0, 0)
    shared_crypto_destination = "0xLAUNDRY_BOSS_MAIN_WALLET"
    
    anomalous_deposits.append([f"DEP_{str(dep_id_counter).zfill(5)}", uid, 250000.00, "Papara", mule_time])
    dep_id_counter += 1
    
    mule_time += timedelta(minutes=2)
    anomalous_withdrawals.append([f"WTH_{str(wth_id_counter).zfill(5)}", uid, 248500.00, "BTCTurk", shared_crypto_destination, mule_time])
    wth_id_counter += 1

# Listeleri toplu halde ana DataFrame'lere concat ediyoruz
if anomalous_deposits:
    df_anom_dep = pd.DataFrame(anomalous_deposits, columns=df_deposits.columns)
    df_deposits = pd.concat([df_deposits, df_anom_dep], ignore_index=True)

if anomalous_withdrawals:
    df_anom_wth = pd.DataFrame(anomalous_withdrawals, columns=df_withdrawals.columns)
    df_withdrawals = pd.concat([df_withdrawals, df_anom_wth], ignore_index=True)

# Kronolojik sıralamayı garanti altına alıyoruz
df_deposits = df_deposits.sort_values(by="timestamp").reset_index(drop=True)
df_withdrawals = df_withdrawals.sort_values(by="timestamp").reset_index(drop=True)

# ---------------------------------------------------------
# 4. ÇIKTILARIN DISKE YAZILMASI
# ---------------------------------------------------------
df_users.to_csv("users.csv", index=False)
df_deposits.to_csv("fintech_deposits.csv", index=False)
df_withdrawals.to_csv("crypto_withdrawals.csv", index=False)

print("✅ Veri üretimi tamamlandı: users.csv, fintech_deposits.csv, crypto_withdrawals.csv dosyaları oluşturuldu.")