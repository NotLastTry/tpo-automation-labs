/**
 * Клиентская валидация контактной формы.
 *
 * Форма помечена атрибутом novalidate, поэтому браузер не показывает
 * собственные подсказки, а все сообщения об ошибках формирует этот скрипт.
 * Именно эти тексты проверяют автотесты.
 */
(function () {
  "use strict";

  const form = document.getElementById("contact-form");
  const successPanel = document.getElementById("success-message");
  const requestNumber = document.querySelector("[data-testid='request-number']");
  const messageInput = document.getElementById("message");
  const messageCounter = document.querySelector("[data-testid='message-counter']");
  const consentInput = document.getElementById("consent");

  const FIELDS = ["name", "email", "phone", "topic", "message", "consent"];

  const MESSAGES = {
    nameRequired: "Укажите имя",
    nameLength: "Имя должно содержать от 2 до 40 символов",
    nameFormat: "Имя может содержать только буквы, пробел и дефис",
    emailRequired: "Укажите e-mail",
    emailFormat: "Введите корректный e-mail, например name@example.ru",
    phoneRequired: "Укажите телефон",
    phoneFormat: "Телефон в формате +7 (999) 123-45-67",
    topicRequired: "Выберите тему обращения",
    messageRequired: "Введите сообщение",
    messageLength: "Сообщение должно содержать от 10 до 500 символов",
    consentRequired: "Подтвердите согласие на обработку персональных данных"
  };

  const TOPICS = ["order", "delivery", "return", "other"];

  const rules = {
    name(value) {
      const name = value.trim();
      if (!name) return MESSAGES.nameRequired;
      if (name.length < 2 || name.length > 40) return MESSAGES.nameLength;
      if (!/^[А-ЯЁA-Z][А-ЯЁA-Z \-]*$/i.test(name)) return MESSAGES.nameFormat;
      return "";
    },

    email(value) {
      const email = value.trim();
      if (!email) return MESSAGES.emailRequired;
      if (!/^[^\s@]+@[^\s@]+\.[A-Za-z]{2,}$/.test(email)) return MESSAGES.emailFormat;
      return "";
    },

    phone(value) {
      const phone = value.trim();
      if (!phone) return MESSAGES.phoneRequired;
      if (!/^\+7 \(\d{3}\) \d{3}-\d{2}-\d{2}$/.test(phone)) return MESSAGES.phoneFormat;
      return "";
    },

    topic(value) {
      if (!value || !TOPICS.includes(value)) return MESSAGES.topicRequired;
      return "";
    },

    message(value) {
      const message = value.trim();
      if (!message) return MESSAGES.messageRequired;
      if (message.length < 10 || message.length > 500) return MESSAGES.messageLength;
      return "";
    },

    consent(checked) {
      if (!checked) return MESSAGES.consentRequired;
      return "";
    }
  };

  function controlFor(field) {
    return field === "consent" ? consentInput : document.getElementById(field);
  }

  function valueFor(field) {
    const control = controlFor(field);
    return field === "consent" ? control.checked : control.value;
  }

  function setError(field, message) {
    const wrapper = form.querySelector('[data-field="' + field + '"]');
    const error = document.querySelector('[data-testid="' + field + '-error"]');
    const control = controlFor(field);

    wrapper.classList.toggle("field--invalid", Boolean(message));
    error.textContent = message;

    if (message) {
      control.setAttribute("aria-invalid", "true");
    } else {
      control.removeAttribute("aria-invalid");
    }
  }

  function validateField(field) {
    const message = rules[field](valueFor(field));
    setError(field, message);
    return message === "";
  }

  function clearErrors() {
    FIELDS.forEach(function (field) {
      setError(field, "");
    });
  }

  function showSuccess() {
    // Номер обращения имитирует ответ сервера: 5 цифр.
    requestNumber.textContent = String(Math.floor(10000 + Math.random() * 90000));
    form.hidden = true;
    successPanel.hidden = false;
    successPanel.scrollIntoView({ behavior: "smooth", block: "center" });
  }

  function resetView() {
    clearErrors();
    form.hidden = false;
    successPanel.hidden = true;
    updateCounter();
    document.getElementById("name").focus();
  }

  function updateCounter() {
    messageCounter.textContent = messageInput.value.length + " / 500";
  }

  form.addEventListener("submit", function (event) {
    event.preventDefault();

    const invalidFields = FIELDS.filter(function (field) {
      return !validateField(field);
    });

    if (invalidFields.length > 0) {
      controlFor(invalidFields[0]).focus();
      return;
    }

    showSuccess();
  });

  // Повторная проверка поля после исправления: ошибка исчезает сразу,
  // как только пользователь ввёл корректное значение.
  FIELDS.forEach(function (field) {
    const control = controlFor(field);
    const eventName = field === "consent" || field === "topic" ? "change" : "input";

    control.addEventListener(eventName, function () {
      const wrapper = form.querySelector('[data-field="' + field + '"]');
      if (wrapper.classList.contains("field--invalid")) {
        validateField(field);
      }
    });
  });

  messageInput.addEventListener("input", updateCounter);

  form.addEventListener("reset", function () {
    // Сброс значений происходит после события, поэтому чистим разметку асинхронно.
    window.setTimeout(resetView, 0);
  });

  document.getElementById("new-request").addEventListener("click", function () {
    form.reset();
    resetView();
  });

  updateCounter();
})();
