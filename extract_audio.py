import os
import subprocess
import glob

def main():
    # 実行中のフォルダパスを取得
    current_dir = os.path.dirname(os.path.abspath(__file__))
    
    # フォルダ内の .mov ファイルをすべて取得
    mov_files = glob.glob(os.path.join(current_dir, "*.mov"))
    
    if not mov_files:
        print("エラー: 同じフォルダに .mov ファイルが見つかりません。")
        return

    print(f"対象ファイル数: {len(mov_files)}件")
    print("-" * 30)

    for i, file_path in enumerate(mov_files, 1):
        filename = os.path.basename(file_path)
        output_filename = os.path.splitext(filename)[0] + ".mp3"
        output_path = os.path.join(current_dir, output_filename)
        
        print(f"[{i}/{len(mov_files)}] 変換中... {filename}")

        # ffmpegコマンド
        # -vn: 映像を無効化 (Video None) -> これで個人情報を完全カット
        # -acodec libmp3lame: MP3変換
        # -q:a 2: 高音質 (VBR形式、文字起こし精度確保のため)
        cmd = [
            "ffmpeg",
            "-i", file_path,
            "-vn",
            "-acodec", "libmp3lame",
            "-q:a", "2",
            "-y",  # 上書き確認なしで実行
            "-loglevel", "error", # 余計なログを出さない
            output_path
        ]

        try:
            subprocess.run(cmd, check=True)
            print(f"   -> 完了: {output_filename}")
        except subprocess.CalledProcessError:
            print(f"   -> 失敗: {filename}")

    print("-" * 30)
    print("すべての処理が完了しました。")

if __name__ == "__main__":
    main()