import secrets
import string

class AhmdPasswordGenerator:
    def __init__(self):
        self.letters_lower = string.ascii_lowercase
        self.letters_upper = string.ascii_uppercase
        self.numbers = string.digits
        self.symbols = '!@#$%&*+-=?'
        self.confusing_chars = 'il1Lo0O'

    def Ahmd_random(self, length=12, use_upper=True, use_numbers=True, use_symbols=True, avoid_confusing=True):
        chars = self.letters_lower
        
        if use_upper:
            chars += self.letters_upper
        if use_numbers:
            chars += self.numbers
        if use_symbols:
            chars += self.symbols
        if avoid_confusing:
            for confusing in self.confusing_chars:
                chars = chars.replace(confusing, '')
        
        password = []
        if use_upper:
            password.append(secrets.choice(self.letters_upper))
        if use_numbers:
            password.append(secrets.choice(self.numbers))
        if use_symbols:
            password.append(secrets.choice(self.symbols))
        
        remaining = length - len(password)
        for _ in range(remaining):
            password.append(secrets.choice(chars))
        
        secrets.SystemRandom().shuffle(password)
        return ''.join(password)

    def Ahmd_memorable(self, word_count=3, separator='-', add_number=True):
        words = ['sun', 'moon', 'star', 'sky', 'sea', 'river', 'mountain', 
                'forest', 'flower', 'bird', 'fish', 'light', 'shadow', 'dream']
        
        chosen_words = secrets.SystemRandom().sample(words, word_count)
        password = separator.join(chosen_words)
        
        if add_number:
            number = str(secrets.randbelow(90) + 10)
            password += number
        
        return password

    def Ahmd_check_strength(self, password):
        score = 0
        notes = []
        
        if len(password) >= 12:
            score += 2
            notes.append("✓ Good length")
        elif len(password) >= 8:
            score += 1
            notes.append("✓ Fair length")
        else:
            notes.append("✗ Too short")
        
        has_upper = any(c in self.letters_upper for c in password)
        has_lower = any(c in self.letters_lower for c in password)
        has_number = any(c in self.numbers for c in password)
        has_symbol = any(c in self.symbols for c in password)
        
        if has_upper:
            score += 1
            notes.append("✓ Has uppercase")
        if has_lower:
            score += 1
            notes.append("✓ Has lowercase")
        if has_number:
            score += 1
            notes.append("✓ Has numbers")
        if has_symbol:
            score += 1
            notes.append("✓ Has symbols")
        
        strength = "Weak"
        if score >= 6:
            strength = "Strong"
        elif score >= 4:
            strength = "Good"
        
        return {"strength": strength, "score": score, "notes": notes}

# Example usage
if __name__ == "__main__":
    ahmd = AhmdPasswordGenerator()
    
    print("🔐 Ahmd's Password Generator")
    print("1. Strong random password:")
    strong_pass = ahmd.Ahmd_random(length=16, use_symbols=True)
    print(f"   {strong_pass}")
    print(f"   Strength: {ahmd.Ahmd_check_strength(strong_pass)['strength']}")
    
    print("\n2. Memorable password:")
    mem_pass = ahmd.Ahmd_memorable(word_count=4, add_number=True)
    print(f"   {mem_pass}")
    
    print("\n3. Quick password:")
    quick_pass = ahmd.Ahmd_random(length=10, use_symbols=False)
    print(f"   {quick_pass}")