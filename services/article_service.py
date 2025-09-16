from dotenv import load_dotenv
from langchain_google_genai import GoogleGenerativeAI
from langchain.prompts import PromptTemplate
from models.article import Article
from models.dictionary import Dictionary
from models.task import Task
from repositories.dictionary_repository import DictionaryRepository
from repositories.task_repository import TaskRepository
from repositories.user_preference_repository import UserPreferenceRepository
from datetime import datetime
import os

load_dotenv()

class ArticleService:
    def __init__(self):
        self.user_preference_repository = UserPreferenceRepository()
        self.dictionary_repository = DictionaryRepository()
        self.task_repository = TaskRepository()

        self.llm = GoogleGenerativeAI(api_key=os.getenv('GEMINI_API_KEY'), model="gemini-2.5-flash")
        self.prompt_template = PromptTemplate(
            input_variables=["theme", "level", "context"],
            template="""
            System: You are an agent who will help with English studies. Generate an article for the user of up to 300 words so they can practice reading the text.
            The article must be based on the selected language.
            Returns the beginning of the article marked with <Article> and the end marked with </Article>.
            From the text of this article, select 3 words to add to your vocabulary, return these words from this example with the translation based on the language provided:
            <Words>
            - Word 1 (Translation)
            - Word 2 (Translation)
            - Word 3 (Translation)
            </Words>
            Theme: {theme}
            Level: {level}
            Language: {language}
            Translation language: {translationLanguage}
            Aditional context: 'Vocabulary words *cannot* be any of these: {context}'
            """
        )

    def generate_article(self, user_id, theme):
        today = datetime.now().replace(hour=0, minute=0, second=0, microsecond=0)
        task = self.task_repository.get_by_date(user_id, today)
        if task:
            raise Exception("Already exists task created today!")
        
        user_preference = self.user_preference_repository.get_by_user(user_id)
        user_dictionary = self.dictionary_repository.get_by_user(user_id)

        if user_dictionary:
            words = [entry.word for entry in user_dictionary]
            context = ', '.join(words)
        else:
            context = ''

        prompt = self.prompt_template.format(
            theme=theme,
            level=user_preference.level,
            language=user_preference.learning_language,
            translationLanguage=user_preference.native_language,
            context=context
        )
        result = self.llm(prompt)
        string_data = result['result'] if isinstance(result, dict) and 'result' in result else result

        split_data = string_data.split('</Article>')
        article = split_data[0].replace('<Article>', '')
        words_data = split_data[1].replace('<Words>', '').replace('</Words>', '').replace('\n', '')
        split_words = words_data.replace(' ', '').split('-')
        cleaned_list = [item for item in split_words if item]
        words = []
        dictionaries = []

        for split_word in cleaned_list:
            word_part, translations_part = split_word.split('(')
            translations_part = translations_part.rstrip(')')
            dictionaries.append(Dictionary(
                word=word_part,
                meaning=translations_part,
                user_id=user_id,
                translation=translations_part,
                language=user_preference.learning_language
            ))
            words.append({
                "word": word_part,
                "translations": translations_part.split(',')
            })

        new_article = Article(
            user_id=user_id,
            text=article,
            language=user_preference.learning_language
        )

        task = self.task_repository.create(
            user_id=user_id,
            date=today,
            new_words=True,
            read=False,
            write=False,
            speak=False,dictionaries=dictionaries,
            articles=[new_article])

        return {
            'article': article,
            'words': words
        }
