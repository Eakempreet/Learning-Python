from translate import Translator


try:
    with open(
        r"D:\Eakem\Learning Python\File I\O\Exercise.Translator\text.txt", mode="r"
    ) as my_file:
        content = my_file.read()
        translator = Translator(to_lang="ja")
        translation = translator.translate(content)
        print(translation)

        with open(
            r"D:\Eakem\Learning Python\File I\O\Exercise.Translator\translated.txt",
            mode="w",
            encoding="utf-8",
        ) as my_file2:
            my_file2.write(translation)


except FileNotFoundError as err:
    print("Check your file path, Silly", err)
