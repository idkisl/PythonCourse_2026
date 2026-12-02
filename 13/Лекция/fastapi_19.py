# model_validator: проверка нескольких полей одновременно.
from pydantic import BaseModel, model_validator, ValidationError

class Loan(BaseModel):
    status: str
    reader: str | None = None

    @model_validator(mode='after')
    def check_loan(self):
        if self.status not in ['available', 'issued']:
            raise ValueError('Неизвестный статус')
        if self.status == 'issued' and not self.reader:
            raise ValueError('У выданной книги должен быть читатель')
        return self


try:
    print(Loan(status='available'))
    print(Loan(status='issued'))
except ValidationError as error:
    print(error)
