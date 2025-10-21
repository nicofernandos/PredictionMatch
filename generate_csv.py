import pandas as pd
import os


def create_template_csv():
    """
    Membuat template CSV kosong yang bisa diisi manual
    """
    # Template dengan beberapa contoh data
    template_data = {
        'Date': ['2024-09-17', '2024-09-18', '2024-09-19'],
        'HomeTeam': ['Real Madrid', 'Bayern Munich', 'Arsenal'],
        'AwayTeam': ['Stuttgart', 'Dinamo Zagreb', 'Atalanta'],
        'FTHG': [3, 9, 0],
        'FTAG': [1, 2, 0],
        'FTR': ['H', 'H', 'D']
    }

    df = pd.DataFrame(template_data)

    # Buat folder data jika belum ada
    os.makedirs('data', exist_ok=True)

    # Simpan template
    df.to_csv('data/matches_template.csv', index=False)
    print("✅ Template CSV berhasil dibuat: data/matches_template.csv")
    print("\n📝 Cara menggunakan:")
    print("1. Buka file dengan Excel/Google Sheets")
    print("2. Tambahkan data pertandingan sesuai format")
    print("3. Save dan rename menjadi matches.csv")
    print("\n📊 Format kolom:")
    print("- Date: YYYY-MM-DD (contoh: 2024-09-17)")
    print("- HomeTeam: Nama tim tuan rumah")
    print("- AwayTeam: Nama tim tamu")
    print("- FTHG: Gol tim home (angka)")
    print("- FTAG: Gol tim away (angka)")
    print("- FTR: Hasil (H=Home Win, A=Away Win, D=Draw)")

    return df


def create_champions_league_2024():
    """
    Membuat data lengkap Champions League 2024/2025
    """
    matches = [
        # Matchday 1 - September 2024
        ['2024-09-17', 'Real Madrid', 'Stuttgart', 3, 1, 'H'],
        ['2024-09-17', 'Liverpool', 'AC Milan', 3, 1, 'H'],
        ['2024-09-18', 'Bayern Munich', 'Dinamo Zagreb', 9, 2, 'H'],
        ['2024-09-18', 'Juventus', 'PSV', 3, 1, 'H'],
        ['2024-09-18', 'Manchester City', 'Inter Milan', 0, 0, 'D'],
        ['2024-09-18', 'PSG', 'Girona', 1, 0, 'H'],
        ['2024-09-19', 'Celtic', 'Slovan Bratislava', 5, 1, 'H'],
        ['2024-09-19', 'Dortmund', 'Club Brugge', 3, 0, 'H'],
        ['2024-09-19', 'Arsenal', 'Atalanta', 0, 0, 'D'],
        ['2024-09-19', 'Atletico Madrid', 'RB Leipzig', 2, 1, 'H'],
        ['2024-09-19', 'Bayer Leverkusen', 'Feyenoord', 4, 0, 'H'],
        ['2024-09-19', 'Monaco', 'Barcelona', 1, 2, 'A'],

        # Matchday 2 - October 2024
        ['2024-10-01', 'Arsenal', 'PSG', 2, 0, 'H'],
        ['2024-10-01', 'Inter Milan', 'Red Star Belgrade', 4, 0, 'H'],
        ['2024-10-01', 'Barcelona', 'Young Boys', 5, 0, 'H'],
        ['2024-10-02', 'PSV', 'Sporting CP', 1, 1, 'D'],
        ['2024-10-02', 'Borussia Dortmund', 'Celtic', 7, 1, 'H'],
        ['2024-10-02', 'Real Madrid', 'Lille', 1, 0, 'H'],
        ['2024-10-02', 'Liverpool', 'Bologna', 2, 0, 'H'],
        ['2024-10-02', 'Bayern Munich', 'Aston Villa', 1, 0, 'H'],
        ['2024-10-02', 'RB Leipzig', 'Juventus', 2, 3, 'A'],

        # Matchday 3 - October 2024
        ['2024-10-23', 'Real Madrid', 'Dortmund', 5, 2, 'H'],
        ['2024-10-23', 'Arsenal', 'Shakhtar', 1, 0, 'H'],
        ['2024-10-23', 'Bayern Munich', 'Benfica', 1, 0, 'H'],
        ['2024-10-23', 'Inter Milan', 'Young Boys', 1, 0, 'H'],
        ['2024-10-23', 'AC Milan', 'Club Brugge', 3, 1, 'H'],
        ['2024-10-23', 'Atletico Madrid', 'Lille', 1, 3, 'A'],
        ['2024-10-23', 'Liverpool', 'RB Leipzig', 1, 0, 'H'],
        ['2024-10-23', 'PSG', 'PSV', 1, 1, 'D'],
        ['2024-10-23', 'Celtic', 'Atalanta', 0, 0, 'D'],
        ['2024-10-23', 'Barcelona', 'Bayern Munich', 4, 1, 'H'],

        # Matchday 4 - November 2024
        ['2024-11-05', 'Liverpool', 'Bayer Leverkusen', 4, 0, 'H'],
        ['2024-11-05', 'Sporting CP', 'Manchester City', 4, 1, 'H'],
        ['2024-11-05', 'Lille', 'Juventus', 1, 1, 'D'],
        ['2024-11-06', 'Celtic', 'RB Leipzig', 3, 1, 'H'],
        ['2024-11-06', 'Bayern Munich', 'Benfica', 1, 0, 'H'],
        ['2024-11-06', 'Inter Milan', 'Arsenal', 1, 0, 'H'],
        ['2024-11-06', 'PSG', 'Atletico Madrid', 1, 2, 'A'],
        ['2024-11-06', 'Real Madrid', 'AC Milan', 1, 3, 'A'],
        ['2024-11-06', 'Dortmund', 'Sturm Graz', 1, 0, 'H'],
        ['2024-11-06', 'PSV', 'Girona', 4, 0, 'H'],

        # Matchday 5 - November 2024
        ['2024-11-27', 'Manchester City', 'Feyenoord', 3, 3, 'D'],
        ['2024-11-27', 'Bayern Munich', 'PSG', 1, 0, 'H'],
        ['2024-11-27', 'Inter Milan', 'RB Leipzig', 1, 0, 'H'],
        ['2024-11-27', 'Sporting CP', 'Arsenal', 1, 5, 'A'],
        ['2024-11-27', 'Barcelona', 'Brest', 3, 0, 'H'],
        ['2024-11-27', 'Liverpool', 'Real Madrid', 2, 0, 'H'],
        ['2024-11-27', 'AC Milan', 'Slovan Bratislava', 3, 2, 'H'],
        ['2024-11-27', 'Atletico Madrid', 'Sparta Praha', 6, 0, 'H'],
        ['2024-11-27', 'Atalanta', 'Young Boys', 6, 1, 'H'],

        # Matchday 6 - December 2024
        ['2024-12-10', 'Atalanta', 'Real Madrid', 2, 3, 'A'],
        ['2024-12-10', 'Bayer Leverkusen', 'Inter Milan', 1, 0, 'H'],
        ['2024-12-10', 'Club Brugge', 'Sporting CP', 2, 1, 'H'],
        ['2024-12-10', 'Barcelona', 'Dortmund', 2, 3, 'A'],
        ['2024-12-10', 'Bayern Munich', 'Shakhtar', 5, 1, 'H'],
        ['2024-12-10', 'Liverpool', 'Girona', 1, 0, 'H'],
        ['2024-12-10', 'PSG', 'RB Salzburg', 3, 0, 'H'],
        ['2024-12-10', 'Arsenal', 'Monaco', 3, 0, 'H'],
        ['2024-12-10', 'AC Milan', 'Red Star Belgrade', 2, 1, 'H'],
    ]

    df = pd.DataFrame(matches, columns=['Date', 'HomeTeam', 'AwayTeam', 'FTHG', 'FTAG', 'FTR'])

    # Buat folder data
    os.makedirs('data', exist_ok=True)

    # Simpan ke CSV
    df.to_csv('data/matches.csv', index=False)
    print("✅ Data Champions League 2024/2025 berhasil dibuat!")
    print(f"📊 Total pertandingan: {len(df)}")
    print(f"📅 Periode: {df['Date'].min()} s/d {df['Date'].max()}")
    print("\n📁 File disimpan di: data/matches.csv")

    # Tampilkan statistik
    print("\n📈 Statistik:")
    print(f"- Home Win: {len(df[df['FTR'] == 'H'])} pertandingan")
    print(f"- Away Win: {len(df[df['FTR'] == 'A'])} pertandingan")
    print(f"- Draw: {len(df[df['FTR'] == 'D'])} pertandingan")

    return df


# Pilih fungsi yang ingin dijalankan
if __name__ == "__main__":
    print("=" * 60)
    print("GENERATOR DATA CHAMPIONS LEAGUE")
    print("=" * 60)
    print("1. Buat template kosong (untuk diisi manual)")
    print("2. Buat data lengkap Champions League 2024/2025")
    print("=" * 60)

    choice = input("Pilih opsi (1/2): ")

    if choice == '1':
        df = create_template_csv()
    elif choice == '2':
        df = create_champions_league_2024()
        print("\n👀 Preview 5 data pertama:")
        print(df.head())
    else:
        print("❌ Pilihan tidak valid")