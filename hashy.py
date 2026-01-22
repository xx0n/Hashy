import pyfiglet
import os
import time
import hashlib
from rich import print

class hashy:
    def __init__(self):
        self.title =  f"{pyfiglet.figlet_format('Hashy', font='5lineoblique')}"
        self._lastMatch = None

    def _wipe(self):
        os.system('cls' if os.name == 'nt' else 'clear')

    def defaultStart(self):
        self._wipe()
        self._displayMenu()
        self._selector()

    def _displayMenu(self):
        print(f"[cyan1 bold]{self.title}[/cyan1 bold]")
        lastMatch = ""
        if self._lastMatch is not None:
            if self._lastMatch == True:
                lastMatch = "  ⋯  Last Match:✅"
            else:
                lastMatch = "  ⋯  Last Match:❌"

        print(f"[hot_pink]Made by[/hot_pink] [deep_pink2 bold italic underline blink]xx0n[/deep_pink2 bold italic underline blink]  ⋯  [gold3]Quit via [yellow3 italic]exit[/yellow3 italic][/gold3]{lastMatch}")
        print("[cyan1]━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━[cyan1]")
        print("[cyan1]0 • Generate Hash from File\n1 • Compare file hashes\n2 • Algorithm List\n[cyan1]")
        
    def _errorFallback(self, err):
        self._wipe()
        print(f"[red bold]ERROR: {err}[/red bold]\n\nPress Enter to return to menu...")
        input()
        self.defaultStart()

    def _selector(self):
        option = 0
        while True:
            try:
                option = input("> ")
                if option.lower() == "exit":
                    break
                
                elif int(option) > 2 or int(option) < 0:
                    raise Exception("Invalid Input")
                
                self._wipe()
                
                option = int(option)

                match option:
                    case 0:
                        print("[khaki3]Enter file path[/khaki3]")
                        filePath = str(input("> "))
                        print("[khaki3]Enter algorithm (See option 2)[/khaki3]")
                        algo = str(input(">"))
                        
                        if not self._checkAlgo(algo) and algo != "exit":
                            while True:
                                self._wipe()
                                print("[red]Algorithm unavailable.[red]\n[khaki3]Try again.[/khaki3]")
                                algo = str(input(">"))
                                if self._checkAlgo(algo):
                                    break
                        elif algo.lower() == "exit":
                            self.defaultStart()
                            break
                        
                        digest = self.genHash(filePath, algo)
                        self._wipe()
                        print(f"Digest: {digest}")
                        input("\n\nPress Enter to return to menu...")
                        self.defaultStart()
                        break

                    case 1:
                        print("[khaki3]Enter 1st file path[/khaki3]")
                        filePath1 = str(input(">"))

                        print("[khaki3]Enter 2nd file path[/khaki3]")
                        filePath2 = str(input(">"))
                        
                        print("\n[khaki3]Enter algorithm (see option 2)[/khaki3]")
                        algo = str(input(">"))

                        digest1 = self.genHash(filePath1, algo)
                        digest2 = self.genHash(filePath2, algo)

                        if not self._checkAlgo(algo) and algo != "exit":
                            while True:
                                self._wipe()
                                print("[red]Algorithm unavailable.[red]\n[khaki3]Try again.[/khaki3]")
                                algo = input(">")
                                if self._checkAlgo(algo):
                                    break
                        elif algo.lower() == "exit":
                            self.defaultStart()
                            break

                        self._wipe()
                        if digest1 == digest2:
                            print("[green]Hashes match.[/green]")
                            self._lastMatch = True
                        else:
                            print("[red]Hashes do not match.[/red]")
                            self._lastMatch = False
                        input("\nPress Enter to return to menu...")
                        self.defaultStart()
                        break

                    case 2:
                        self._wipe()
                        print("[khaki3][underline]Available algorithms[/underline][bold]\nmd5\nsha1\nsha224\nsha256\nsha384\nsha512\nsha3_224\nsha3_256\nsha3_256\nsha3_384\nsha3_512\nshake_128\nshake_256\nblake2b\nblake2s[/khaki3][/bold]")
                        input("\nPress Enter to return to menu...")
                        self.defaultStart()
                        break
            except Exception as err:
                self._errorFallback(err)
                break
        self._wipe()
    
    def _checkAlgo(self, algo):
        if algo in ["md5","sha1", "sha224", "sha256", "sha384", "sha512", "sha3_224", "sha3_256", "sha3_384", "sha3_512", "shake_128", "shake_256", "blake2b", "blake2s"]:
            return True
        else:
            return False

    def genHash(self, filePath, algo='md5'):
        hashFunc = hashlib.new(algo)

        with open(filePath, 'rb') as f:
            while chunk := f.read(8192):
                hashFunc.update(chunk)

        return hashFunc.hexdigest()
            
if __name__ == "__main__":
    program = hashy()
    program.defaultStart()
