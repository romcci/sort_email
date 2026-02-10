class EmailSorter:
    def __init__(self, emails):
        self.emails = emails
    
    def sort_by_date(self):
        """
        Сортировка писем по дате (от новых к старым)
        """
        return sorted(
            self.emails, 
            key=lambda x: x['date'], 
            reverse=True
        )
    
    # В будущем можно добавить другие методы сортировки:
    # def sort_by_sender(self):
    # def sort_by_subject(self):
    # def sort_by_body(self):
