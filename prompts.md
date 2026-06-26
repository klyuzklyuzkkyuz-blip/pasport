# Промты для генерации изображений документов и людей с документами

В этом файле собраны высококачественные промты для использования в Midjourney, Stable Diffusion, DALL-E 3 и других нейросетях.

**Важно:** Все промты направлены на создание *несуществующих* (вымышленных) лиц и документов, что исключает нарушение чьих-либо прав.

---

## 1. Человек, держащий документ (Selfie / ID Verification)

Этот тип изображений часто используется для демонстрации процесса верификации личности.

### Midjourney / DALL-E 3
> **Prompt (EN):** A high-quality, realistic photo of a diverse person holding a generic, fictional international identification card close to their face. The person is looking at the camera with a neutral expression. Soft natural lighting, shallow depth of field, blurred indoor background. The ID card has a placeholder photo and fake text, no real personal data. 8k resolution, cinematic lighting.
>
> **Промт (RU):** Реалистичное фото человека, держащего вымышленное международное удостоверение личности рядом с лицом. Человек смотрит в камеру с нейтральным выражением лица. Мягкое естественное освещение, малая глубина резкости, размытый фон помещения. На карте — заглушка вместо фото и вымышленный текст.

### Stable Diffusion (XL or v1.5)
> **Prompt:** (realistic, photorealistic:1.3), photo of a young woman holding a blue fictional passport, (holding document near face:1.2), looking at camera, neutral expression, indoor lighting, (highly detailed skin, masterpiece, 8k, ultra-detailed), blurred background.
> **Negative Prompt:** (deformed, distorted, disfigured:1.3), poorly drawn hands, extra fingers, mutated hands, (bad anatomy), (text, watermark, logo), blurry, grainy, out of focus.

---

## 2. Крупный план вымышленного паспорта (Close-up)

Изображение самого документа на столе или в руках.

### Midjourney
> **Prompt (EN):** Extreme close-up of a fictional, generic international passport lying on a wooden table. The cover is dark blue with gold embossed emblems of a non-existent country. Highly detailed texture of the leather-like paper, macro photography, soft sunlight hitting the surface.
>
> **Промт (RU):** Экстремально крупный план вымышленного международного паспорта, лежащего на деревянном столе. Темно-синяя обложка с золотым тиснением эмблем несуществующей страны. Детализированная текстура, макросъемка, мягкий солнечный свет.

### Stable Diffusion
> **Prompt:** macro photo of a fictional identity document, (leather texture:1.2), gold foil stamping, (fictional symbols), intricate patterns, professional photography, sharp focus, (depth of field:1.3).
> **Negative Prompt:** real passport, existing country names, real people, (blurry, low quality, distorted), messy.

---

## 3. Офисный стиль (Business/Official)

Человек в деловой одежде показывает документ.

### Midjourney
> **Prompt (EN):** A professional businessman in a grey suit holding a fictional corporate ID badge. Bright office background, professional studio lighting, sharp focus, 8k, realistic skin textures.
>
> **Промт (RU):** Профессиональный бизнесмен в сером костюме, держащий вымышленный корпоративный пропуск. Яркий офисный фон, студийное освещение, резкий фокус, реалистичные текстуры кожи.

---

## Советы по генерации:
1. **Руки:** Нейросети (особенно старые версии) часто плохо рисуют пальцы, держащие предметы. Используйте негативные промты (`extra fingers`, `deformed hands`) или инструменты Inpainting для исправления.
2. **Текст:** Нейросети плохо справляются с читаемым текстом. Если вам нужен конкретный текст, его лучше наложить позже в графическом редакторе.
3. **Модели:** Для Stable Diffusion лучше использовать специализированные фотореалистичные модели, такие как *Realistic Vision* или *Juggernaut XL*.
