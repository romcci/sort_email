// Инициализация данных
const emails = [
    {
        sender: "boss@yandex.ru",
        subject: "Отчёт за месяц",
        date: new Date(2025, 0, 15, 9, 30),
        body: "Пришли отчёт до конца дня."
    },
    {
        sender: "shop@ozon.ru",
        subject: "Ваш чек",
        date: new Date(2025, 0, 10, 14, 5),
        body: "Спасибо за покупку!"
    },
    {
        sender: "friend@gmail.com",
        subject: "Встреча",
        date: new Date(2025, 0, 18, 20, 15),
        body: "Давай увидимся в субботу."
    },
    {
        sender: "news@vc.ru",
        subject: "Новости IT",
        date: new Date(2025, 0, 5, 8, 0),
        body: "Подборка новостей за неделю."
    },
    {
        sender: "bank@tinkoff.ru",
        subject: "Пополнение счёта",
        date: new Date(2025, 0, 12, 11, 45),
        body: "Ваш счёт пополнен на 5000₽."
    }
];

// Функция рендеринга писем
function renderEmails(emailList) {
    const emailContainer = document.querySelector('.email-list');
    
    // Очищаем контейнер
    emailContainer.innerHTML = '';
    
    // Создаем элементы для каждого письма
    emailList.forEach(email => {
        const emailItem = document.createElement('div');
        emailItem.classList.add('email-item');
        
        emailItem.innerHTML = `
            <div class="sender">От: ${email.sender}</div>
            <div class="subject">Тема: ${email.subject}</div>
            <div class="date">Дата: ${email.date.toLocaleString()}</div>
            <div class="body">${email.body}</div>
            <hr>
        `;
        
        emailContainer.appendChild(emailItem);
    });
}

// Функция сортировки по дате
function sortByDate() {
    return emails.sort((a, b) => {
        return b.date - a.date;
    });
}

// Обработчики событий
function addEventListeners() {
    const sortButton = document.querySelector('.sort-button');
    
    sortButton.addEventListener('click', () => {
        const sortedEmails = sortByDate();
        renderEmails(sortedEmails);
    });
}

// Инициализация приложения
function init() {
    renderEmails(emails);
    addEventListeners();
}

// Запуск приложения при загрузке DOM
document.addEventListener('DOMContentLoaded', init);
