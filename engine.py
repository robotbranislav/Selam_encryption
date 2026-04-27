import os
import json


class SelamCode:
    def __init__(self, dict_path="selam_crypt/cmudict-0.7b"):
        self.dict_path = dict_path
        self.word_to_sounds = {}  # dict --> word : phonetic sound
        self.rhyme_map = {}  # dict --> groups words with same phonetic sound
        self._load_and_clean()

    def extract_tail(self, phonetic_sounds):  # founds the phonetic tail of a word
        for i in range(len(phonetic_sounds)-1, -1, -1):
            if any(char.isdigit() for char in phonetic_sounds[i]):
                return " ".join(phonetic_sounds[i:])
        return " ".join(phonetic_sounds)

    def _load_and_clean(self):
        if not os.path.exists(self.dict_path):
            print(f" file not found at {self.dict_path}")
            return
        with open(self.dict_path, 'r', encoding='latin-1') as file_data:
            for line in file_data:  # to skip comments and empty lines
                if line.startswith(';;;') or not (line_part := line.split()):
                    continue
                # Cleans the word: lowercase and letters only
                raw_word = line_part[0].lower()
                clean_word = "".join(filter(str.isalpha, raw_word))
                if not clean_word:
                    continue

                # maps the word to its phonetic sound into the dict
                phonetic_sounds = line_part[1:]
                self.word_to_sounds[clean_word] = phonetic_sounds

                # group words in the rhyme map based on sound tail
                rhyme_tail = self.extract_tail(phonetic_sounds)
                self.rhyme_map.setdefault(rhyme_tail, []).append(clean_word)

            self._sort_rhyme_map()

    def _sort_rhyme_map(self):  # deletes duplicates and sorts dict alphabeticaly
        self.rhyme_map = {
            sound_key: sorted(list(set(word_list)))
            for sound_key, word_list in self.rhyme_map.items()
        }
