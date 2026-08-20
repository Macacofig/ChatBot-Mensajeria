export type CollectionState<T> = {
  data: T[]
  loading: boolean
  error: string | null
}
