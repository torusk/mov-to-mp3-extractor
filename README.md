# MOV to MP3 Converter for NotebookLM

フォルダ内の `.mov` 動画ファイルから音声だけを抽出し、`.mp3` に一括変換するPythonスクリプトです。

## 特徴
- **プライバシー保護**: 映像データ（画面共有など）を完全に削除し、音声のみを抽出します。
- **NotebookLM最適化**: AIの書き起こし精度を保ちつつ、アップロード容量を削減します。
- **一括処理**: スクリプトを実行するディレクトリ内のすべての `.mov` を自動検出します。

## 必要要件
- macOS (Mac mini推奨)
- Python 3
- FFmpeg (`brew install ffmpeg`)

## 使い方

1. このリポジトリをクローンするか、`extract_audio.py` をダウンロードします。
2. 変換したい `.mov` ファイルと同じフォルダにスクリプトを配置します。
3. ターミナルでそのフォルダに移動し、以下のコマンドを実行します。

```bash
python3 extract_audio.py
```

4. 同一フォルダ内に `.mp3` ファイルが生成されます。

## 技術仕様
- Audio Codec: libmp3lame
- Quality: VBR Scale 2 (平均190kbps前後の高音質)
- Video Stream: Disabled (`-vn` option)

## License
MIT