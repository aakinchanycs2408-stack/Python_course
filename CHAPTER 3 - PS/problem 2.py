letter = ''' Dear <|Name|>, 
          You are selected! 
          <|Date|> '''

print(letter.replace("<|Name|>","aakinchan").replace("<|Date|>", "21 june 2050"))