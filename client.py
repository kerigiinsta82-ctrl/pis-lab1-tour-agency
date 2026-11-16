from client_short import ClientShort

ADDRESS_MAX_LENGTH = 200


class Client(ClientShort):
    FIELDS = ClientShort.FIELDS + ("address",)

    def to_short(self):
        return ClientShort.from_client(self)

    def __str__(self):
        return f"Клиент #{self.client_id}: {self.full_name}, тел.: {self.phone}, адрес: {self.address}"

    @staticmethod
    def validate_address(value):
        return ClientShort._validate_string(value, "Адрес", ADDRESS_MAX_LENGTH)

    @property
    def address(self):
        return self.__address

    @address.setter
    def address(self, value):
        self.__address = Client.validate_address(value)
