import './style.css'

const form = document.querySelector<HTMLFormElement>('#shorten-form')
const urlInput = document.querySelector<HTMLInputElement>('#url-input')
const resultDiv = document.querySelector<HTMLDivElement>('#result')
const shortUrlLink = document.querySelector<HTMLAnchorElement>('#short-url-link')
const errorDiv = document.querySelector<HTMLDivElement>('#error')
const submitBtn = document.querySelector<HTMLButtonElement>('#submit-btn')

const API_URL = 'http://localhost:5000/api/shorten'

if (form && urlInput && resultDiv && shortUrlLink && errorDiv && submitBtn) {
  
  form.addEventListener('submit', async (e) => {
    e.preventDefault()
    
    resultDiv.classList.add('hidden')
    errorDiv.classList.add('hidden')
    errorDiv.textContent = ''
    submitBtn.disabled = true
    submitBtn.textContent = 'Shortening...'

    const originalUrl = urlInput.value

    try {
      const response = await fetch(API_URL, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({ url: originalUrl }),
      })

      const data = await response.json()

      if (!response.ok) {
        throw new Error(data.error || 'Something went wrong')
      }

      // Success!
      shortUrlLink.href = data.short_url
      shortUrlLink.textContent = data.short_url
      resultDiv.classList.remove('hidden')
      
    } catch (err) {
      errorDiv.classList.remove('hidden')
      if (err instanceof Error) {
        errorDiv.textContent = err.message
      } else {
        errorDiv.textContent = 'An unexpected error occurred'
      }
    } finally {
      submitBtn.disabled = false
      submitBtn.textContent = 'Shorten It'
    }
  })
}
