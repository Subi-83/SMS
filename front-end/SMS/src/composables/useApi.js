import axios from 'axios'
import { ref } from 'vue'

const BASE_URL = '/api/method/'

export function useApi() {
  const loading = ref(false)
  const error = ref(null)

  const callApi = async (method, params = {}, options = {}) => {
    loading.value = true
    error.value = null

    try {
      const config = {
        method: options.method || 'GET',
        url: `${BASE_URL}${method}`,
        headers: {
          'Content-Type': 'application/json',
          'X-Frappe-CSRF-Token': window.csrf_token || 'fetch',
        },
      }

      if (options.method === 'POST' || options.method === 'PUT') {
        config.data = params
      } else {
        config.params = params
      }

      const response = await axios(config)
      return response.data.message || response.data
    } catch (err) {
      error.value = err.response?.data?.exception || 'Something went wrong'
      throw error.value
    } finally {
      loading.value = false
    }
  }

  return { callApi, loading, error }
}
