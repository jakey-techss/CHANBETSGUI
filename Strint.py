class Strint():
    def get_int(self,value,Error):
        number = ""
        for x in value:
            if x in ["1","2","3","4","5","6","7","8","9","0"]:
                number += x
        if number != "":
            return int(number)
        else:
            print(Error)
    def get_float(self,value,Error):
        number = ""
        for x in value:
            if x in ["1","2","3","4","5","6","7","8","9","0","."]:
                number += x
        if number != "":
            if number.count(".") == 0 or number.count(".")==1:
                return float(number)
            else:
                print(Error)
        else:
            print(Error)