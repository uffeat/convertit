class Text(str):
    @property
    def DEV(self):
        return True


text = Text('uffe')

print('text:', text)
print('text.DEV:', text.DEV)