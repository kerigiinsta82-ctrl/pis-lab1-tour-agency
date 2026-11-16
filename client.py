import json
import re

NAME_PATTERN = re.compile(r"[А-ЯЁA-Z][а-яёa-z]+(?:-[А-ЯЁA-Z][а-яёa-z]+)?")
PHONE_PATTERN = re.compile(r"(?:\+7|8)\d{10}")
NAME_MAX_LENGTH = 50
ADDRESS_MAX_LENGTH = 200


class Client:
    FIELDS = ("client_id", "last_name", "first_name", "patronymic", "phone", "address")
    OPTIONAL_FIELDS = ("patronymic",)
    STRING_SEPARATOR = ";"

    def __init__(self, *args, **kwargs):
        if len(args) == 1 and not kwargs and isinstance(args[0], (str, dict)):
            args, kwargs = (), self._parse(args[0])
        values = self._bind_arguments(args, kwargs)
        for field in self.FIELDS:
            setattr(self, field, values[field])

    @classmethod
    def _bind_arguments(cls, args, kwargs):
        if len(args) > len(cls.FIELDS):
            raise TypeError(f"Ожидается не более {len(cls.FIELDS)} аргументов, "
                            f"передано {len(args)}")
        values = dict(zip(cls.FIELDS, args))
        for name, value in kwargs.items():
            if name not in cls.FIELDS:
                raise TypeError(f"Неизвестное поле: {name!r}")
            if name in values:
                raise TypeError(f"Поле {name!r} передано дважды")
            values[name] = value
        for field in cls.OPTIONAL_FIELDS:
            values.setdefault(field, None)
        missing = [field for field in cls.FIELDS if field not in values]
        if missing:
            raise TypeError(f"Не заданы поля: {', '.join(missing)}")
        return values

    @classmethod
    def _parse(cls, data):
        if isinstance(data, dict):
            return dict(data)
        text = data.strip()
        if text.startswith("{"):
            return cls._parse_json(text)
        return cls._parse_separated(text)

    @staticmethod
    def _parse_json(text):
        try:
            data = json.loads(text)
        except json.JSONDecodeError as error:
            raise ValueError(f"Некорректный JSON: {error}") from error
        if not isinstance(data, dict):
            raise ValueError("JSON должен описывать объект")
        return data

    @classmethod
    def _parse_separated(cls, text):
        parts = text.split(cls.STRING_SEPARATOR, len(cls.FIELDS) - 1)
        if len(parts) != len(cls.FIELDS):
            raise ValueError(f"Строка должна содержать {len(cls.FIELDS)} полей, "
                             f"разделённых {cls.STRING_SEPARATOR!r}")
        return dict(zip(cls.FIELDS, (part.strip() for part in parts)))

    @property
    def full_name(self):
        parts = (self.last_name, self.first_name, self.patronymic)
        return " ".join(part for part in parts if part)

    @property
    def short_name(self):
        initials = " ".join(f"{part[0]}." for part in (self.first_name, self.patronymic) if part)
        return f"{self.last_name} {initials}"

    def to_dict(self):
        return {field: getattr(self, field) for field in self.FIELDS}

    def __str__(self):
        return (f"Клиент #{self.client_id}: {self.full_name}, "
                f"тел.: {self.phone}, адрес: {self.address}")

    def short_str(self):
        return f"{self.short_name}, тел.: {self.phone}"

    def __repr__(self):
        args = ", ".join(f"{field}={value!r}" for field, value in self.to_dict().items())
        return f"{type(self).__name__}({args})"

    def __eq__(self, other):
        if type(self) is not type(other):
            return NotImplemented
        return self.to_dict() == other.to_dict()

    __hash__ = None

    @staticmethod
    def _validate_string(value, field_name, max_length, pattern=None, required=True):
        if value is None and not required:
            return None
        if not isinstance(value, str):
            raise TypeError(f"Поле «{field_name}» должно быть строкой")
        value = value.strip()
        if not value:
            if required:
                raise ValueError(f"Поле «{field_name}» не может быть пустым")
            return None
        if len(value) > max_length:
            raise ValueError(f"Поле «{field_name}» длиннее {max_length} символов")
        if pattern is not None and not pattern.fullmatch(value):
            raise ValueError(f"Поле «{field_name}» имеет неверный формат: {value!r}")
        return value

    @staticmethod
    def validate_client_id(value):
        if isinstance(value, str) and value.strip().isdigit():
            value = int(value)
        if isinstance(value, bool) or not isinstance(value, int):
            raise TypeError("ID клиента должен быть целым числом")
        if value <= 0:
            raise ValueError("ID клиента должен быть положительным")
        return value

    @staticmethod
    def validate_last_name(value):
        return Client._validate_string(value, "Фамилия", NAME_MAX_LENGTH, NAME_PATTERN)

    @staticmethod
    def validate_first_name(value):
        return Client._validate_string(value, "Имя", NAME_MAX_LENGTH, NAME_PATTERN)

    @staticmethod
    def validate_patronymic(value):
        return Client._validate_string(value, "Отчество", NAME_MAX_LENGTH, NAME_PATTERN,
                                       required=False)

    @staticmethod
    def validate_phone(value):
        if isinstance(value, str):
            value = re.sub(r"[\s()\-]", "", value)
        value = Client._validate_string(value, "Телефон", 12, PHONE_PATTERN)
        return "+7" + value[-10:]

    @staticmethod
    def validate_address(value):
        return Client._validate_string(value, "Адрес", ADDRESS_MAX_LENGTH)

    @property
    def client_id(self):
        return self.__client_id

    @client_id.setter
    def client_id(self, value):
        self.__client_id = Client.validate_client_id(value)

    @property
    def last_name(self):
        return self.__last_name

    @last_name.setter
    def last_name(self, value):
        self.__last_name = Client.validate_last_name(value)

    @property
    def first_name(self):
        return self.__first_name

    @first_name.setter
    def first_name(self, value):
        self.__first_name = Client.validate_first_name(value)

    @property
    def patronymic(self):
        return self.__patronymic

    @patronymic.setter
    def patronymic(self, value):
        self.__patronymic = Client.validate_patronymic(value)

    @property
    def phone(self):
        return self.__phone

    @phone.setter
    def phone(self, value):
        self.__phone = Client.validate_phone(value)

    @property
    def address(self):
        return self.__address

    @address.setter
    def address(self, value):
        self.__address = Client.validate_address(value)
