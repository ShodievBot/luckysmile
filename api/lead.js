function cleanText(value, maxLength = 1000) {
  return String(value || '')
    .replace(/[<>]/g, '')
    .trim()
    .slice(0, maxLength);
}

function escapeTelegramHtml(value) {
  return String(value)
    .replace(/&/g, '&amp;')
    .replace(/</g, '&lt;')
    .replace(/>/g, '&gt;');
}

module.exports = async function handler(req, res) {
  if (req.method !== 'POST') {
    return res.status(405).json({
      ok: false,
      message: 'Метод не разрешён.'
    });
  }

  try {
    const token = process.env.TELEGRAM_BOT_TOKEN;
    const chatId = process.env.TELEGRAM_CHAT_ID;

    if (!token || !chatId) {
      return res.status(500).json({
        ok: false,
        message: 'Telegram не настроен.'
      });
    }

    const body = req.body || {};

    const name = cleanText(body.name, 120);
    const phone = cleanText(body.phone, 80);
    const service = cleanText(body.service, 160);
    const message = cleanText(body.message, 1000);
    const agree = Boolean(body.agree);
    const website = cleanText(body.website, 200);

    // Скрытое поле против простых спам-ботов
    if (website) {
      return res.status(200).json({
        ok: true,
        message: 'Спасибо! Мы скоро свяжемся с вами.'
      });
    }

    if (!name || !phone || !agree) {
      return res.status(400).json({
        ok: false,
        message: 'Заполните имя, телефон и согласие на обработку данных.'
      });
    }

    const text = `
<b>🦷 Новая заявка с сайта Lucky Smile</b>

<b>👤 Имя:</b> ${escapeTelegramHtml(name)}
<b>📞 Телефон:</b> ${escapeTelegramHtml(phone)}
<b>📝 Услуга:</b> ${escapeTelegramHtml(service || 'Не выбрана')}

<b>💬 Комментарий:</b>
${escapeTelegramHtml(message || 'Нет комментария')}

<b>🌐 Источник:</b> сайт Lucky Smile
`;

    const telegramResponse = await fetch(`https://api.telegram.org/bot${token}/sendMessage`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json'
      },
      body: JSON.stringify({
        chat_id: chatId,
        text,
        parse_mode: 'HTML'
      })
    });

    if (!telegramResponse.ok) {
      return res.status(500).json({
        ok: false,
        message: 'Не удалось отправить заявку в Telegram.'
      });
    }

    return res.status(200).json({
      ok: true,
      message: 'Спасибо! Заявка отправлена. Мы скоро свяжемся с вами.'
    });
  } catch (error) {
    return res.status(500).json({
      ok: false,
      message: 'Ошибка сервера. Попробуйте позже.'
    });
  }
};
